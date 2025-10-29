


document.addEventListener('DOMContentLoaded', function () {

    choise_menu();

    Promise.all([loadGroupTypeData()]);
});

// Отображает зеленым выбранную страницу в меню
function choise_menu() {

    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-menu a');
    const navReferencesLinks = document.querySelectorAll('.nav-references-menu a');

    navLinks.forEach(link => {

        const linkHref = link.getAttribute('href');

        // Для ссылки "Справочники" - проверяем если путь содержит /references/
        if (linkHref === '/pages/references/equipment' && currentPath.includes('/references/')) {
            link.classList.add('active');
        }
        // Для остальных ссылок - точное совпадение
        else if (linkHref === currentPath) {
            link.classList.add('active');
        }
    });

    navReferencesLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
}

let equipmentData = []; // Храним исходные данные

// Загружаем данные о типах
async function loadGroupTypeData() {
    try {
        const response = await fetch('/type/group/list_full/');

        if (!response.ok) {
            throw new Error(`Ошибка загрузки: ${response.status}`);
        }

        equipmentData = await response.json();
        displayGroupTypeData(equipmentData);

    } catch (error) {
        showError(`Не удалось загрузить данные: ${error.message}`);
    }
}

// Загружаем данные о типах
function displayGroupTypeData(groupTypes) {
    const tree = document.getElementById('equipment-tree');

    tree.innerHTML = ''; //Очищаем дерево

    groupTypes.forEach((group, index) => {
        const row = document.createElement('div');
        row.className = 'tree-row';
        row.dataset.index = index;

        row.innerHTML = `
            <div class="grid-cell" data-field="groupName" data-id="${group.id}">
                <span class="cell-text">${escapeHtml(group.name)}</span>                
            </div>             
        `;

        tree.appendChild(row);
    });
}

function createTreeGroupTypes(groupType, parentElement) {

    let level = 0;

    const groupTypeGroup = document.createElement('div');
    groupTypeGroup.className = 'typeGroup-group';
    parentElement.appendChild(groupTypeGroup);

    // Создаем строку Group
    const groupRow = createGroupRow(groupType, level);
    groupTypeGroup.appendChild(groupRow);

    const groupTypeBody = document.createElement('div');
    groupTypeBody.className = 'typeGroup-body';
    groupTypeGroup.appendChild(groupTypeBody);
}

// Функция создания строки Set
function createSetRow(set, fullParrentPath = '', level) {
    const setRow = document.createElement('div');
    setRow.className = 'set-row';



    setRow.innerHTML = `
        <div class="set-check-box cell" data-set-id="${set.id}">
            <label><input type="checkbox" class="set-checkbox"></label>
        </div>
        <div class="set-text" data-set-id="${set.id}">
            <p class="set-row-text" style="padding-left: ${level * 20}px;">
                <span class="set-toggle">▽</span>
                ${fullParrentPath}${set.pos_name || ''}${set.name ? ` - ${set.name}` : ''}
            </p>
        </div>
        `;

    return setRow;
}


//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////



function displayEquipmentData(equipments) {
    const grid = document.getElementById('equipmentGrid');
    const loadingMessage = document.getElementById('loadingMessage');
    const errorMessage = document.getElementById('errorMessage');

    // Скрываем сообщения
    loadingMessage.style.display = 'none';
    errorMessage.style.display = 'none';

    // Показываем таблицу
    grid.style.display = 'grid';

    // Очищаем предыдущие данные (кроме заголовков)
    const existingDataRows = grid.querySelectorAll('.grid-row:not(.add-new-row)');
    existingDataRows.forEach(row => row.remove());

    // Добавляем данные
    equipments.forEach((equipment, index) => {
        const row = document.createElement('div');
        row.className = 'grid-row';
        row.dataset.index = index;

        row.innerHTML = `
            <div class="grid-cell editable" data-field="art" data-id="${equipment.id}">
                <span class="cell-text">${escapeHtml(equipment.art)}</span>
                <input class="cell-input" type="text" value="${escapeHtml(equipment.art)}" style="display: none;">
            </div>  
            <div class="grid-cell editable" data-field="name" data-id="${equipment.id}">
                <span class="cell-text">${escapeHtml(equipment.name)}</span>
                <input class="cell-input" type="text" value="${escapeHtml(equipment.name)}" style="display: none;">
            </div>     
            <div class="grid-cell editable" data-field="DI" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.DI || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.DI || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="DO" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.DO || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.DO || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="AI" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.AI || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.AI || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="AO" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.AO || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.AO || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="RTD" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.RTD || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.RTD || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="AIR" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.AIR || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.AIR || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="WT" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.WT || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.WT || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="protocol" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.protocol || '')}</span>
                <input class="cell-input" type="text" value="${escapeHtml(equipment.characteristic?.protocol || '')}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="PS" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.PS || '')}</span>
                <select class="cell-select" style="display: none;">
                    <option value=""></option>
                    <option value="AC" ${equipment.characteristic?.PS === 'AC' ? 'selected' : ''}>AC</option>
                    <option value="DC" ${equipment.characteristic?.PS === 'DC' ? 'selected' : ''}>DC</option>
                </select>
            </div>
            <div class="grid-cell editable" data-field="U" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.U || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.U || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="I" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.I || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.I || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="P" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.P || '')}</span>
                <input class="cell-input" type="number" value="${equipment.characteristic?.P || ''}" style="display: none;">
            </div>
            <div class="grid-cell editable" data-field="type" data-id="${equipment.id}" data-characteristic="${equipment.characteristic?.id || ''}">
                <span class="cell-text">${escapeHtml(equipment.characteristic?.type || '')}</span>
                <select class="cell-select" style="display: none;">
                    <option value=""></option>
                    <option value="∆" ${equipment.characteristic?.type === '∆' ? 'selected' : ''}>∆</option>
                    <option value="Y" ${equipment.characteristic?.type === 'Y' ? 'selected' : ''}>Y</option>
                </select>
            </div>
            
            <div class="grid-cell editable" data-field="company_id" data-id="${equipment.id}">
                <span class="cell-text">${escapeHtml(equipment.company?.short_name || '')}</span>
                <select class="cell-select company-select" style="display: none;" data-original-value="${equipment.company_id}">
                    <option value=""></option>
                    <!-- Опции будут загружены динамически -->
                </select>
            </div>
            
            <div class="grid-cell editable" data-field="unit_id" data-id="${equipment.id}">
                <span class="cell-text">${escapeHtml(equipment.unit?.short_name || '')}</span>
                <select class="cell-select unit-select" style="display: none;" data-original-value="${equipment.unit_id}">
                    <option value=""></option>
                    <!-- Опции будут загружены динамически -->
                </select>
            </div>
            <div class="grid-cell editable" data-field="type_id" data-id="${equipment.id}" data-type-id="${equipment.type?.id || ''}">
                <span class="cell-text" onclick="openTypeSelection(${equipment.id})" style="cursor: pointer; width: 100%;">
                    ${escapeHtml(equipment.type?.name || '')}
                 </span>
            </div>
            <div class="grid-cell actions-cell">
                <button class="btn btn-save" onclick="saveEquipment(${equipment.id})" style="display: none;">Сохранить</button>
                <button class="btn btn-cancel" onclick="cancelEdit(${equipment.id})" style="display: none;">Отмена</button>
                <button class="btn btn-edit" onclick="startEdit(${equipment.id})">Редакт.</button>
                <button class="btn btn-delete" onclick="deleteEquipment(${equipment.id})">Удалить</button>
            </div>
        `;

        grid.appendChild(row);
    });

    // Добавляем обработчики для редактирования ячеек
    addCellEditListeners();
}

function addCellEditListeners() {
    document.querySelectorAll('.editable').forEach(cell => {
        cell.addEventListener('dblclick', function () {
            const equipmentId = this.dataset.id;
            startEdit(equipmentId, this.dataset.field);
        });
    });
}

async function startEdit(equipmentId, specificField = null) {
    const row = document.querySelector(`.grid-row [data-id="${equipmentId}"]`).closest('.grid-row');

    // Показываем кнопки Сохранить/Отмена, скрываем Редакт.
    row.querySelector('.btn-save').style.display = 'block';
    row.querySelector('.btn-cancel').style.display = 'block';
    row.querySelector('.btn-edit').style.display = 'none';

    // Загружаем справочные данные если еще не загружены
    if (companiesData.length === 0 || unitsData.length === 0) {
        await loadReferenceData();
    }

    // Активируем редактирование ячеек
    const editableCells = specificField
        ? row.querySelectorAll(`[data-field="${specificField}"]`)
        : row.querySelectorAll('.editable');

    editableCells.forEach(cell => {
        const text = cell.querySelector('.cell-text');
        const input = cell.querySelector('.cell-input');
        const select = cell.querySelector('.cell-select');

        text.style.display = 'none';

        if (input) {
            input.style.display = 'block';
            if (specificField) input.focus();
        }
        if (select) {
            select.style.display = 'block';

            // Заполняем выпадающие списки данными
            if (select.classList.contains('company-select')) {
                const originalValue = select.dataset.originalValue;
                populateCompanySelect(select, parseInt(originalValue));
            } else if (select.classList.contains('unit-select')) {
                const originalValue = select.dataset.originalValue;
                populateUnitSelect(select, parseInt(originalValue));
            }

            if (specificField) select.focus();
        }
    });
}

function cancelEdit(equipmentId) {
    const row = document.querySelector(`.grid-row [data-id="${equipmentId}"]`).closest('.grid-row');

    // Скрываем кнопки Сохранить/Отмена
    row.querySelector('.btn-save').style.display = 'none';
    row.querySelector('.btn-cancel').style.display = 'none';
    row.querySelector('.btn-edit').style.display = 'block';

    // Восстанавливаем исходные значения
    row.querySelectorAll('.editable').forEach(cell => {
        const text = cell.querySelector('.cell-text');
        const input = cell.querySelector('.cell-input');
        const select = cell.querySelector('.cell-select');

        text.style.display = 'block';
        if (input) input.style.display = 'none';
        if (select) select.style.display = 'none';

        // Восстанавливаем выбранные значения в селектах
        if (select) {
            const originalValue = select.dataset.originalValue;
            if (select.classList.contains('company-select')) {
                select.value = originalValue;
            } else if (select.classList.contains('unit-select')) {
                select.value = originalValue;
            }
        }
    });
}

async function saveEquipment(equipmentId) {
    const row = document.querySelector(`.grid-row [data-id="${equipmentId}"]`).closest('.grid-row');
    const equipment = equipmentData.find(e => e.id == equipmentId);

    if (!equipment) {
        alert('Оборудование не найдено');
        return;
    }

    // Собираем данные для отправки в формате SEquipmentWithCharacteristicAdd
    const payload = {
        // Основные поля оборудования 
        id: null,
        art: null,
        name: null,
        company_id: null,
        unit_id: null,
        type_id: null,
        characteristic: null
    };

    // Заполняем основные поля оборудования    
    const artCell = row.querySelector('[data-field="art"]');
    const nameCell = row.querySelector('[data-field="name"]');
    const companyCell = row.querySelector('[data-field="company_id"]');
    const unitCell = row.querySelector('[data-field="unit_id"]');
    const typeCell = row.querySelector('[data-field="type_id"]');

    payload.id = equipmentId;
    payload.art = artCell.querySelector('.cell-input')?.value || null;
    payload.name = nameCell.querySelector('.cell-input')?.value || null;
    payload.company_id = companyCell.querySelector('.cell-select')?.value ? parseInt(companyCell.querySelector('.cell-select').value) : null;
    payload.unit_id = unitCell.querySelector('.cell-select')?.value ? parseInt(unitCell.querySelector('.cell-select').value) : null;
    payload.type_id = typeCell ? parseInt(typeCell.dataset.typeId) || null : null;

    // Собираем характеристики
    const characteristicData = {};
    let hasCharacteristicData = false;

    const characteristicFields = ['DI', 'DO', 'AI', 'AO', 'RTD', 'AIR', 'WT', 'protocol', 'PS', 'U', 'I', 'P', 'type'];
    characteristicFields.forEach(field => {
        const cell = row.querySelector(`[data-field="${field}"]`);
        if (cell) {
            let value;
            const input = cell.querySelector('.cell-input');
            const select = cell.querySelector('.cell-select');

            if (input) {
                value = input.value;
            } else if (select) {
                value = select.value;
            }

            if (value !== null && value !== '' && value !== undefined) {
                characteristicData[field] = isNaN(value) ? value : Number(value);
                hasCharacteristicData = true;
            } else {
                characteristicData[field] = null;
            }
        }
    });

    // Добавляем характеристики только если есть данные
    if (hasCharacteristicData) {
        characteristicData.equipment_id = equipmentId;
        payload.characteristic = characteristicData;
    } else {
        payload.characteristic = null;
    }

    try {
        const response = await fetch('/equipment/update_with_characteristic/', {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error(`Ошибка обновления: ${response.status}`);
        }

        const result = await response.json();

        // Обновляем отображаемые значения в таблице
        row.querySelectorAll('.editable').forEach(cell => {
            const text = cell.querySelector('.cell-text');
            const input = cell.querySelector('.cell-input');
            const select = cell.querySelector('.cell-select');

            if (input) {
                text.textContent = input.value || '';
            } else if (select) {
                const selectedOption = select.options[select.selectedIndex];
                text.textContent = selectedOption.textContent || '';
                select.dataset.originalValue = select.value;
            }

            text.style.display = 'block';
            if (input) input.style.display = 'none';
            if (select) select.style.display = 'none';
        });

        // Скрываем кнопки Сохранить/Отмена
        row.querySelector('.btn-save').style.display = 'none';
        row.querySelector('.btn-cancel').style.display = 'none';
        row.querySelector('.btn-edit').style.display = 'block';

        // Обновляем локальные данные
        await loadEquipmentData();

    } catch (error) {
        alert(`Ошибка при сохранении: ${error.message}`);
        cancelEdit(equipmentId);
    }
}

function showError(message) {
    const loadingMessage = document.getElementById('loadingMessage');
    const errorMessage = document.getElementById('errorMessage');

    loadingMessage.style.display = 'none';
    errorMessage.style.display = 'block';
    errorMessage.textContent = message;
}

function escapeHtml(unsafe) {
    if (unsafe === null || unsafe === undefined) return '';
    return unsafe
        .toString()
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

// Функция для удаления оборудования
async function deleteEquipment(equipmentId) {
    const equipment = equipmentData.find(e => e.id === equipmentId);
    if (!equipment) return;

    if (!confirm(`Вы уверены, что хотите удалить оборудование "${equipment.name}" (артикул: ${equipment.art})?`)) {
        return;
    }

    try {
        const response = await fetch(`/equipment/delete/${equipmentId}/`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            }
        });

        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }

        await loadEquipmentData();

    } catch (error) {
        alert(`Ошибка при удалении оборудования: ${error.message}`);
    }
}


let companiesData = [];
let unitsData = [];

// Загружаем данные компаний и единиц измерения при старте
async function loadReferenceData() {
    try {
        const [companiesResponse, unitsResponse] = await Promise.all([
            fetch('/company/list/'),
            fetch('/unit/list/')
        ]);

        if (!companiesResponse.ok || !unitsResponse.ok) {
            throw new Error('Ошибка загрузки справочников');
        }

        companiesData = await companiesResponse.json();
        unitsData = await unitsResponse.json();

    } catch (error) {
        console.error('Ошибка загрузки справочных данных:', error);
    }
}

// Функция для заполнения выпадающего списка компаний
function populateCompanySelect(selectElement, selectedCompanyId) {
    selectElement.innerHTML = '<option value=""></option>';

    companiesData.forEach(company => {
        const option = document.createElement('option');
        option.value = company.id;
        option.textContent = company.short_name;
        option.selected = company.id === selectedCompanyId;
        selectElement.appendChild(option);
    });
}

// Функция для заполнения выпадающего списка единиц измерения
function populateUnitSelect(selectElement, selectedUnitId) {
    selectElement.innerHTML = '<option value=""></option>';

    unitsData.forEach(unit => {
        const option = document.createElement('option');
        option.value = unit.id;
        option.textContent = unit.short_name;
        option.selected = unit.id === selectedUnitId;
        selectElement.appendChild(option);
    });
}

let selectedTypeForNew = null;



// Функция для добавления нового оборудования
async function addNewEquipment() {
    // Собираем данные оборудования
    const equipmentData = {
        art: document.getElementById('newArt').value.trim(),
        name: document.getElementById('newName').value.trim(),
        company_id: document.getElementById('newCompanyId').value ? parseInt(document.getElementById('newCompanyId').value) : null,
        unit_id: document.getElementById('newUnitId').value ? parseInt(document.getElementById('newUnitId').value) : null,
        type_id: selectedTypeForNew ? selectedTypeForNew.id : null // Используем selectedTypeForNew
    };

    // Проверяем обязательные поля
    if (!equipmentData.art || !equipmentData.name || !equipmentData.company_id || !equipmentData.unit_id || !equipmentData.type_id) {
        alert('Пожалуйста, заполните артикул, название оборудования, компанию, ед. изм., тип');
        return;
    }

    // Собираем характеристики
    const characteristicData = {
        DI: document.getElementById('newDI').value ? parseInt(document.getElementById('newDI').value) : null,
        DO: document.getElementById('newDO').value ? parseInt(document.getElementById('newDO').value) : null,
        AI: document.getElementById('newAI').value ? parseInt(document.getElementById('newAI').value) : null,
        AO: document.getElementById('newAO').value ? parseInt(document.getElementById('newAO').value) : null,
        RTD: document.getElementById('newRTD').value ? parseInt(document.getElementById('newRTD').value) : null,
        AIR: document.getElementById('newAIR').value ? parseInt(document.getElementById('newAIR').value) : null,
        WT: document.getElementById('newWT').value ? parseInt(document.getElementById('newWT').value) : null,
        protocol: document.getElementById('newProtocol').value.trim() || null,
        PS: document.getElementById('newPS').value || null,
        U: document.getElementById('newU').value ? parseInt(document.getElementById('newU').value) : null,
        I: document.getElementById('newI').value ? parseInt(document.getElementById('newI').value) : null,
        P: document.getElementById('newP').value ? parseInt(document.getElementById('newP').value) : null,
        type: document.getElementById('newConnectionType').value || null
    };

    // Проверяем, есть ли хоть одна характеристика
    const hasCharacteristicData = Object.values(characteristicData).some(val =>
        val !== null && val !== '' && val !== undefined
    );

    const payload = {
        ...equipmentData,
        characteristic: hasCharacteristicData ? characteristicData : null
    };

    try {

        const response = await fetch('/equipment/add_with_characteristic/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error(`Ошибка добавления: ${response.status}`);
        }

        const result = await response.json();


        clearNewEquipmentForm();

        // Обновляем таблицу
        await loadEquipmentData();

    } catch (error) {
        alert(`Ошибка при добавлении оборудования: ${error.message}`);
    }
}

// Функция для очистки формы
function clearNewEquipmentForm() {
    document.getElementById('newArt').value = '';
    document.getElementById('newName').value = '';
    document.getElementById('newDI').value = '';
    document.getElementById('newDO').value = '';
    document.getElementById('newAI').value = '';
    document.getElementById('newAO').value = '';
    document.getElementById('newRTD').value = '';
    document.getElementById('newAIR').value = '';
    document.getElementById('newWT').value = '';
    document.getElementById('newProtocol').value = '';
    document.getElementById('newPS').value = '';
    document.getElementById('newU').value = '';
    document.getElementById('newI').value = '';
    document.getElementById('newP').value = '';
    document.getElementById('newConnectionType').value = '';
    document.getElementById('newCompanyId').value = '';
    document.getElementById('newUnitId').value = '';

    // Восстанавливаем кнопку выбора типа
    resetTypeSelectionButton();
}

// Функция для сброса кнопки выбора типа
function resetTypeSelectionButton() {
    const typeCell = document.querySelector('.add-new-row [data-field="type_id"]');
    if (typeCell) {
        typeCell.innerHTML = `
            <button class="btn btn-select-type" onclick="openTypeSelection('new')">Выбрать тип</button>
            <span id="selectedTypeName" style="display: none; margin-left: 5px;"></span>
        `;
    }

    selectedTypeForNew = null;
}

// Обновите функцию confirmTypeSelection для работы с новым оборудованием
function confirmTypeSelection() {
    if (!selectedType) {
        alert('Пожалуйста, выберите тип оборудования');
        return;
    }

    if (currentEquipmentId === 'new') {
        // Для строки добавления нового оборудования
        updateNewEquipmentType(selectedType);
    } else {
        // Для существующего оборудования
        updateTypeCell(currentEquipmentId, selectedType);
    }

    closeTypeModal();
}

// Функция для обновления типа в строке добавления нового оборудования
function updateNewEquipmentType(type) {
    const typeCell = document.querySelector('.add-new-row [data-field="type_id"]');
    if (!typeCell) return;

    // Заменяем кнопку на выбранный тип
    typeCell.innerHTML = `
        <span class="cell-text" style="cursor: pointer; width: 100%; text-align: center; font-weight: 500; color: #2e7d32;">
            ${escapeHtml(type.name)}
        </span>
    `;

    // Сохраняем выбранный тип
    selectedTypeForNew = type;

    // Добавляем обработчик для повторного открытия выбора типа
    const typeText = typeCell.querySelector('.cell-text');
    typeText.addEventListener('click', function () {
        openTypeSelection('new');
    });
}


// Заполняем выпадающие списки компаний и единиц измерения при загрузке
async function loadReferenceData() {
    try {
        const [companiesResponse, unitsResponse] = await Promise.all([
            fetch('/company/list/'),
            fetch('/unit/list/')
        ]);

        if (!companiesResponse.ok || !unitsResponse.ok) {
            throw new Error('Ошибка загрузки справочников');
        }

        companiesData = await companiesResponse.json();
        unitsData = await unitsResponse.json();

        // Заполняем выпадающие списки для нового оборудования
        populateCompanySelect(document.getElementById('newCompanyId'), null);
        populateUnitSelect(document.getElementById('newUnitId'), null);

    } catch (error) {
        console.error('Ошибка загрузки справочных данных:', error);
    }
}




// Глобальные переменные для управления типами
let typeGroupsData = [];
let currentEquipmentId = null;
let selectedType = null;

// Функция для открытия окна выбора типа
async function openTypeSelection(equipmentId) {
    currentEquipmentId = equipmentId;
    selectedType = null;

    try {
        const response = await fetch('/type/group/list_full/');
        if (!response.ok) {
            throw new Error('Ошибка загрузки типов оборудования');
        }

        typeGroupsData = await response.json();
        displayTypeTree();
        document.getElementById('typeSelectionModal').style.display = 'block';

    } catch (error) {
        alert(`Ошибка при загрузке типов: ${error.message}`);
    }
}

// Функция для отображения дерева типов
function displayTypeTree() {
    const container = document.getElementById('typeTreeContainer');
    container.innerHTML = '';

    // Информация о выбранном типе
    const selectedInfo = document.createElement('div');
    selectedInfo.id = 'selectedTypeInfo';
    selectedInfo.className = 'selected-type-info';
    selectedInfo.style.display = 'none';
    selectedInfo.innerHTML = '<strong>Выбран тип:</strong> <span id="selectedTypeDisplay"></span>';
    container.appendChild(selectedInfo);

    // Дерево типов
    const tree = document.createElement('div');
    tree.className = 'type-tree';

    typeGroupsData.forEach(group => {
        const groupElement = document.createElement('div');
        groupElement.className = 'type-group';

        groupElement.innerHTML = `
            <div class="type-group-header" onclick="toggleTypeGroup(this)">
                <span class="group-name">${escapeHtml(group.name)}</span>
                <span class="type-group-count">${group.types ? group.types.length : 0}</span>
            </div>
            <div class="type-group-content" style="display: none;">
                ${group.types && group.types.length > 0
                ? group.types.map(type => `
                        <div class="type-item" 
                             data-type-id="${type.id}" 
                             data-type-name="${escapeHtml(type.name)}"
                             onclick="selectType(this, ${type.id}, '${escapeHtml(type.name)}')">
                            <div>
                                <div class="type-name">${escapeHtml(type.name)}</div>
                                ${type.description ? `<div class="type-description">${escapeHtml(type.description)}</div>` : ''}
                            </div>
                        </div>
                    `).join('')
                : '<div class="no-types">Нет доступных типов в этой группе</div>'
            }
            </div>
        `;

        tree.appendChild(groupElement);
    });

    container.appendChild(tree);
}

// Функция для выбора типа
function selectType(element, typeId, typeName) {
    // Убираем выделение у всех типов
    document.querySelectorAll('.type-item').forEach(item => {
        item.classList.remove('selected');
    });

    // Выделяем выбранный тип
    element.classList.add('selected');

    // Сохраняем выбранный тип
    selectedType = {
        id: typeId,
        name: typeName
    };

    // Показываем информацию о выбранном типе
    const selectedInfo = document.getElementById('selectedTypeInfo');
    const selectedDisplay = document.getElementById('selectedTypeDisplay');
    selectedDisplay.textContent = typeName;
    selectedInfo.style.display = 'block';
}

// Функция для раскрытия/скрытия группы
function toggleTypeGroup(header) {
    const content = header.nextElementSibling;
    const isVisible = content.style.display === 'block';

    // Закрываем все другие группы
    document.querySelectorAll('.type-group-content').forEach(groupContent => {
        groupContent.style.display = 'none';
    });

    // Открываем/закрываем текущую группу
    content.style.display = isVisible ? 'none' : 'block';
}


// Функция для обновления ячейки типа в таблице
function updateTypeCell(equipmentId, type) {
    const row = document.querySelector(`.grid-row [data-id="${equipmentId}"]`)?.closest('.grid-row');
    if (!row) return;

    const typeCell = row.querySelector('[data-field="type_id"]');
    const typeText = typeCell?.querySelector('.cell-text');

    if (typeCell && typeText) {
        // Сохраняем ID типа в data-атрибут
        typeCell.dataset.typeId = type.id;
        // Отображаем сокращенное имя типа
        typeText.textContent = type.name;

        // Обновляем локальные данные
        updateTypeInLocalData(equipmentId, type);
    }
}

// Функция для обновления локальных данных
function updateTypeInLocalData(equipmentId, type) {
    const equipment = equipmentData.find(e => e.id == equipmentId);
    if (equipment) {
        equipment.type_id = type.id;
        equipment.type = {
            id: type.id,
            name: type.name
        };
    }
}

// Функция для закрытия модального окна
function closeTypeModal() {
    document.getElementById('typeSelectionModal').style.display = 'none';
    selectedType = null;
    currentEquipmentId = null;
}

// Функция escapeHtml для безопасности
function escapeHtml(unsafe) {
    if (unsafe === null || unsafe === undefined) return '';
    return unsafe
        .toString()
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}