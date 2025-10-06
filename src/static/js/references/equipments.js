
document.addEventListener('DOMContentLoaded', function () {

    // Отображает зеленым выбранную страницу в меню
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

    loadEquipmentData();
    Promise.all([loadReferenceData(), loadEquipmentData()]);
});

let equipmentData = []; // Храним исходные данные

async function loadEquipmentData() {
    try {
        const response = await fetch('/equipment/list_full/');

        if (!response.ok) {
            throw new Error(`Ошибка загрузки: ${response.status}`);
        }

        equipmentData = await response.json();
        displayEquipmentData(equipmentData);

    } catch (error) {
        showError(`Не удалось загрузить данные: ${error.message}`);
    }
}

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
    //const existingRows = grid.querySelectorAll('.grid-row');
    //existingRows.forEach(row => row.remove());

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
            <div class="grid-cell">${escapeHtml(equipment.type?.name || '')}</div>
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
    row.querySelector('.btn-cancel').style.display = 'block'; // БЫЛО: 'none', ДОЛЖНО БЫТЬ: 'block'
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

    // Собираем данные для отправки
    const updateData = {
        id: equipmentId,
        art: null,
        name: null,
        company_id: null,
        unit_id: null,
        characteristic: {}
    };

    // Основные поля
    const artCell = row.querySelector('[data-field="art"]');
    const nameCell = row.querySelector('[data-field="name"]');
    const companyCell = row.querySelector('[data-field="company_id"]');
    const unitCell = row.querySelector('[data-field="unit_id"]');

    updateData.art = artCell.querySelector('.cell-input').value || null;
    updateData.name = nameCell.querySelector('.cell-input').value || null;
    updateData.company_id = companyCell.querySelector('.cell-select').value ? parseInt(companyCell.querySelector('.cell-select').value) : null;
    updateData.unit_id = unitCell.querySelector('.cell-select').value ? parseInt(unitCell.querySelector('.cell-select').value) : null;

    // Характеристики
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

            updateData.characteristic[field] = value ? (isNaN(value) ? value : Number(value)) : null;
        }
    });

    // Добавляем equipment_id для характеристик
    updateData.characteristic.equipment_id = equipmentId;

    // Проверяем, есть ли хотя бы одно непустое значение в характеристиках
    const hasCharacteristicData = Object.values(updateData.characteristic).some(val =>
        val !== null && val !== '' && val !== undefined
    );

    // Если все характеристики пустые, отправляем пустой объект
    if (!hasCharacteristicData) {
        updateData.characteristic = null;
    }

    try {
        const response = await fetch('/equipment/update/', {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(updateData)
        });

        if (!response.ok) {
            throw new Error(`Ошибка обновления: ${response.status}`);
        }

        const result = await response.json();

        // Обновляем отображаемые значения
        row.querySelectorAll('.editable').forEach(cell => {
            const text = cell.querySelector('.cell-text');
            const input = cell.querySelector('.cell-input');
            const select = cell.querySelector('.cell-select');

            if (input) {
                text.textContent = input.value || '';
            } else if (select) {
                // Для селектов обновляем текст выбранного значения
                const selectedOption = select.options[select.selectedIndex];
                text.textContent = selectedOption.textContent || '';

                // Обновляем original value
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

        alert('Данные успешно обновлены!');

    } catch (error) {
        alert(`Ошибка при сохранении: ${error.message}`);
        cancelEdit(equipmentId); // Откатываем изменения при ошибке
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

// Заглушки для функций удаления
function deleteEquipment(id) {
    if (confirm(`Вы уверены, что хотите удалить оборудование ID: ${id}?`)) {
        alert(`Удаление оборудования ID: ${id}`);
        // Реализация удаления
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

// Функция для открытия выбора типа для нового оборудования
function openTypeSelectionForNew() {
    selectedTypeForNew = null;
    openTypeSelection('new');
}

// Функция для добавления нового оборудования
async function addNewEquipment() {
    // Собираем данные оборудования
    const equipmentData = {
        art: document.getElementById('newArt').value.trim(),
        name: document.getElementById('newName').value.trim(),
        company_id: document.getElementById('newCompanyId').value ? parseInt(document.getElementById('newCompanyId').value) : null,
        unit_id: document.getElementById('newUnitId').value ? parseInt(document.getElementById('newUnitId').value) : null,
        type_id: selectedTypeForNew ? selectedTypeForNew.id : null
    };

    // Проверяем обязательные поля
    if (!equipmentData.art || !equipmentData.name) {
        alert('Пожалуйста, заполните артикул и название оборудования');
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
        equipment: equipmentData,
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

        alert('Оборудование успешно добавлено!');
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

    selectedTypeForNew = null;
    document.getElementById('selectedTypeName').textContent = '';
    document.getElementById('selectedTypeName').style.display = 'none';
}

// Обновите функцию confirmTypeSelection для работы с новым оборудованием
function confirmTypeSelection() {
    if (!selectedType) {
        alert('Пожалуйста, выберите тип оборудования');
        return;
    }

    if (currentEquipmentId === 'new') {
        // Для нового оборудования
        selectedTypeForNew = selectedType;
        document.getElementById('selectedTypeName').textContent = selectedType.name;
        document.getElementById('selectedTypeName').style.display = 'inline';
    } else {
        // Для существующего оборудования (ваш существующий код)
        const row = document.querySelector(`.grid-row [data-id="${currentEquipmentId}"]`).closest('.grid-row');
        const typeCell = row.querySelector('[data-field="type_id"] .cell-text');
        if (typeCell) {
            typeCell.textContent = selectedType.name;
            typeCell.closest('.grid-cell').dataset.typeId = selectedType.id;
        }
        updateTypeInLocalData(currentEquipmentId, selectedType);
    }

    closeTypeModal();
}

// Обновите функцию openTypeSelection для поддержки нового оборудования
async function openTypeSelection(equipmentId) {
    currentEquipmentId = equipmentId;
    selectedType = null;

    try {
        const response = await fetch('/type/group/list_full/');
        if (!response.ok) {
            throw new Error('Ошибка загрузки типов оборудования');
        }

        typeGroupsData = await response.json();
        //displayTypeGroups();
        document.getElementById('typeSelectionModal').style.display = 'block';

    } catch (error) {
        alert(`Ошибка при загрузке типов: ${error.message}`);
    }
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




// Функция для открытия модального окна добавления типа
async function openAddTypeModal() {
    try {
        // Заполняем выпадающий список групп
        const groupSelect = document.getElementById('newTypeGroupSelect');
        groupSelect.innerHTML = '<option value="">Выберите группу</option>';
        
        typeGroupsData.forEach(group => {
            const option = document.createElement('option');
            option.value = group.id;
            option.textContent = group.name;
            groupSelect.appendChild(option);
        });
        
        // Очищаем форму
        document.getElementById('newTypeName').value = '';
        document.getElementById('newTypeDescription').value = '';
        document.getElementById('newTypeGroupSelect').value = '';
        
        // Показываем модальное окно добавления типа
        document.getElementById('addTypeModal').style.display = 'block';
        
    } catch (error) {
        alert(`Ошибка при загрузке групп: ${error.message}`);
    }
}

// Функция для закрытия модального окна добавления типа
function closeAddTypeModal() {
    document.getElementById('addTypeModal').style.display = 'none';
}

// Функция для добавления нового типа
async function addNewType() {
    const groupId = document.getElementById('newTypeGroupSelect').value;
    const typeName = document.getElementById('newTypeName').value.trim();
    const typeDescription = document.getElementById('newTypeDescription').value.trim();
    
    // Валидация
    if (!groupId) {
        alert('Пожалуйста, выберите группу оборудования');
        return;
    }
    
    if (!typeName) {
        alert('Пожалуйста, введите название типа');
        return;
    }
    
    // Подготавливаем данные для отправки
    const typeData = {
        name: typeName,
        description: typeDescription,
        group_id: parseInt(groupId)
    };
    
    try {
        const response = await fetch('/type/add/', { // Предполагаемый endpoint
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(typeData)
        });

        if (!response.ok) {
            throw new Error(`Ошибка добавления: ${response.status}`);
        }

        const newType = await response.json();
        
        alert('Тип оборудования успешно добавлен!');
        
        // Закрываем окно добавления
        closeAddTypeModal();
        
        // Обновляем список типов в основном окне выбора
        await refreshTypeGroups();
        
        // Автоматически выбираем только что добавленный тип
        const group = typeGroupsData.find(g => g.id == groupId);
        if (group) {
            // Раскрываем группу с новым типом
            const groupElement = document.querySelector(`[data-group-id="${groupId}"]`);
            if (groupElement) {
                const content = groupElement.nextElementSibling;
                content.style.display = 'block';
                
                // Выделяем новый тип
                const newTypeElement = content.querySelector(`[data-type-id="${newType.id}"]`);
                if (newTypeElement) {
                    // Убираем выделение у всех типов
                    document.querySelectorAll('.type-item').forEach(i => i.classList.remove('selected'));
                    // Выделяем новый тип
                    newTypeElement.classList.add('selected');
                    selectedType = {
                        id: newType.id,
                        name: newType.name
                    };
                }
            }
        }
        
    } catch (error) {
        alert(`Ошибка при добавлении типа: ${error.message}`);
    }
}

// Функция для обновления списка групп и типов
async function refreshTypeGroups() {
    try {
        const response = await fetch('/type/group/list_full/');
        if (!response.ok) {
            throw new Error('Ошибка загрузки типов оборудования');
        }

        typeGroupsData = await response.json();
        displayTypeGroups(); // Перерисовываем список
        
    } catch (error) {
        console.error('Ошибка при обновлении типов:', error);
    }
}

// Обновите функцию displayTypeGroups для добавления data-атрибутов
function displayTypeGroups() {
    const container = document.getElementById('typeGroupsContainer');
    container.innerHTML = '';
    
    typeGroupsData.forEach(group => {
        const groupElement = document.createElement('div');
        groupElement.className = 'type-group';
        
        groupElement.innerHTML = `
            <div class="type-group-header" onclick="toggleTypeGroup(this)" data-group-id="${group.id}">
                <span>${escapeHtml(group.name)}</span>
                <span>${group.types ? group.types.length : 0}</span>
            </div>
            <div class="type-group-content">
                ${group.types && group.types.length > 0 
                    ? group.types.map(type => `
                        <div class="type-item" data-type-id="${type.id}" data-type-name="${escapeHtml(type.name)}">
                            ${escapeHtml(type.name)}
                            ${type.description ? `<br><small>${escapeHtml(type.description)}</small>` : ''}
                        </div>
                    `).join('')
                    : '<div class="no-types">Нет доступных типов</div>'
                }
            </div>
        `;
        
        container.appendChild(groupElement);
    });
    
    // Добавляем обработчики для выбора типа
    container.querySelectorAll('.type-item').forEach(item => {
        item.addEventListener('click', function() {
            // Убираем выделение у всех типов
            container.querySelectorAll('.type-item').forEach(i => i.classList.remove('selected'));
            // Выделяем выбранный тип
            this.classList.add('selected');
            selectedType = {
                id: parseInt(this.dataset.typeId),
                name: this.dataset.typeName
            };
        });
    });
}