const equipmentTree = document.getElementById('equipment-tree');
let select_type_id; //Переменная для сохранения выбранного типа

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

        console.log(`Ошибка: ${error.message}`);

    }
}

// Начинаем создавать дерево
function displayGroupTypeData(groupTypes) {
    const tree = document.getElementById('equipment-tree');

    tree.innerHTML = ''; //Очищаем дерево

    groupTypes.forEach((group, index) => {
        const row = document.createElement('div');
        row.className = 'tree-row';
        row.dataset.index = index;

        createTreeGroupTypes(group, tree);

    });
    createAddGroupRow(tree);
}

// Cоздание дерева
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

    groupType.types.forEach((type, index) => {
        const row = document.createElement('div');
        row.className = 'tree-row';
        row.dataset.index = index;

        createTypeGroup(type, groupTypeBody, level + 1)
    });
    createAddTypeRow(groupTypeBody, 1);


}

// Функция создания строки Group
function createGroupRow(typeGroup, level) {
    const typeGroupRow = document.createElement('div');
    typeGroupRow.className = 'typeGroup-row';

    typeGroupRow.innerHTML = `
        <div class="typeGroup-row-text" data-typeGroup-id="${typeGroup.id}">
            <p class="typeGroup-text" style="padding-left: ${level * 20}px;">
                <span class="typeGroup-toggle">▽</span> ${typeGroup.name}
            </p>
        </div>
        `;

    return typeGroupRow;
}

// Создание группы Type
function createTypeGroup(type, parentElement, level) {

    const typeGroup = document.createElement('div');
    typeGroup.className = 'type-group';
    parentElement.appendChild(typeGroup);

    // Создаем строку Group
    const typeRow = createTypeRow(type, level);
    typeGroup.appendChild(typeRow);

    const typeBody = document.createElement('div');
    typeBody.className = 'type-body';
    typeBody.style = 'display: none';
    typeGroup.appendChild(typeBody);
}

// Функция создания строки Type
function createTypeRow(type, level) {
    const typeRow = document.createElement('div');
    typeRow.className = 'type-row';

    typeRow.innerHTML = `
        <div class="type-row-text" data-type-id="${type.id}">
            <p class="type-text" style="padding-left: ${level * 20}px;">
                <span class="type-toggle">▷</span> ${type.name}
            </p>
        </div>
        `;

    return typeRow;
}

// Функция создания строки добавления Group
function createAddGroupRow(parentElement) {
    const groupAddRow = document.createElement('div');
    groupAddRow.className = 'group-add-row';
    parentElement.appendChild(groupAddRow);
    groupAddRow.onclick = function () {
        openGroupModal();
    };
    groupAddRow.innerHTML = `        
            <p class="group-text">
                + Добавить группу
            </p>        
        `;
}

// Функция создания строки добавления Type
function createAddTypeRow(parentElement, level) {
    const typeAddRow = document.createElement('div');
    typeAddRow.className = 'type-add-row';
    parentElement.appendChild(typeAddRow);
    typeAddRow.onclick = function () {
        openTypeModal();
    };
    typeAddRow.innerHTML = `        
            <p class="type-text" style="padding-left: ${level * 20}px;">
                + Добавить тип
            </p>        
        `;
}

// Функция создания строки добавления Equipment
function createAddEquipmentRow(parentElement, level, typeId) {
    const equipmentAddRow = document.createElement('div');
    equipmentAddRow.className = 'equipment-add-row';
    equipmentAddRow.dataset.typeId = typeId;
    parentElement.appendChild(equipmentAddRow);

    equipmentAddRow.innerHTML = `
            <p class="equipment-text" style="padding-left: ${level * 20}px;">
                + Добавить оборудование
            </p>        
        `;
}

// Функции для работы с группами в модальном окне
function openGroupModal(groupId = null) {
    currentGroupId = groupId;

    const modalTitle = document.getElementById('groupModalTitle');
    const nameInput = document.getElementById('groupName');
    const descriptionInput = document.getElementById('groupDescription');

    if (groupId) {
        // Режим редактирования
        modalTitle.textContent = 'Редактировать группу';
        const group = groupsList.find(g => g.id === groupId);
        if (group) {
            nameInput.value = group.name;
            descriptionInput.value = group.description || '';
        }
    } else {
        // Режим добавления
        modalTitle.textContent = 'Добавить группу';
        nameInput.value = '';
        descriptionInput.value = '';
    }

    document.getElementById('groupModal').style.display = 'block';
}

function closeGroupModal() {
    document.getElementById('groupModal').style.display = 'none';
    currentGroupId = null;
}

async function saveGroup() {
    const name = document.getElementById('groupName').value.trim();
    const description = document.getElementById('groupDescription').value.trim();

    if (!name) {
        alert('Пожалуйста, введите название группы');
        return;
    }

    const groupData = {
        name: name,
        description: description || null
    };

    try {
        let response;

        if (currentGroupId) {
            // Редактирование
            groupData.id = currentGroupId;
            response = await fetch('/type/group/update/', {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(groupData)
            });
        } else {
            // Добавление
            response = await fetch('/type/group/add/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(groupData)
            });
        }


        if (!response.ok) {
            throw new Error(`Ошибка сохранения: ${response.status}`);
        }


        closeGroupModal();
        await loadGroupTypeData();

    } catch (error) {
        alert(`Ошибка при сохранении группы: ${error.message}`);
    }
}

async function deleteGroup(groupId) {
    const group = groupsList.find(g => g.id === groupId);
    if (!group) return;

    if (!confirm(`Вы уверены, что хотите удалить группу "${group.name}"? Все типы в этой группе также будут удалены.`)) {
        return;
    }

    try {
        const response = await fetch(`/type/group/delete/${groupId}/`, {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' }
        });

        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }

        await loadGroupTypeData();

    } catch (error) {
        alert(`Ошибка при удалении группы: ${error.message}`);
    }
}


// Функции для работы с типами
function openTypeModal(typeId = null) {
    currentTypeId = typeId;

    const modalTitle = document.getElementById('typeModalTitle');
    const groupSelect = document.getElementById('typeGroupSelect');
    const nameInput = document.getElementById('typeName');
    const descriptionInput = document.getElementById('typeDescription');

    // Заполняем выпадающий список групп
    groupSelect.innerHTML = '<option value="">Выберите группу</option>';
    equipmentData.forEach(group => {
        const option = document.createElement('option');
        option.value = group.id;
        option.textContent = group.name;
        groupSelect.appendChild(option);
    });

    if (typeId) {
        // Режим редактирования
        modalTitle.textContent = 'Редактировать тип';
        const type = findTypeById(typeId);
        if (type) {
            nameInput.value = type.name;
            descriptionInput.value = type.description || '';
            groupSelect.value = type.group_id;
        }
    } else {
        // Режим добавления
        modalTitle.textContent = 'Добавить тип';
        nameInput.value = '';
        descriptionInput.value = '';
        groupSelect.value = '';
    }

    document.getElementById('typeModal').style.display = 'block';
}

function closeTypeModal() {
    document.getElementById('typeModal').style.display = 'none';
    currentTypeId = null;
}

async function saveType() {
    const groupId = document.getElementById('typeGroupSelect').value;
    const name = document.getElementById('typeName').value.trim();
    const description = document.getElementById('typeDescription').value.trim();

    if (!groupId || !name) {
        alert('Пожалуйста, заполните обязательные поля (группа и название типа)');
        return;
    }

    const typeData = {
        name: name,
        description: description || null,
        group_id: parseInt(groupId)
    };

    try {
        let response;

        if (currentTypeId) {
            // Редактирование
            typeData.id = currentTypeId;
            response = await fetch('/type/update/', {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(typeData)
            });
        } else {
            // Добавление
            response = await fetch('/type/add/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(typeData)
            });
        }

        if (!response.ok) {
            throw new Error(`Ошибка сохранения: ${response.status}`);
        }


        closeTypeModal();
        await loadGroupTypeData();

    } catch (error) {
        alert(`Ошибка при сохранении типа: ${error.message}`);
    }
}

async function deleteType(typeId) {
    const type = findTypeById(typeId);
    if (!type) return;

    if (!confirm(`Вы уверены, что хотите удалить тип "${type.name}"?`)) {
        return;
    }

    try {
        const response = await fetch(`/type/delete/${typeId}/`, {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' }
        });

        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }


        await loadGroupTypeData();

    } catch (error) {
        alert(`Ошибка при удалении типа: ${error.message}`);
    }
}

//-------------------------------------------------------------------------------------------------------------------------------------------------------

// Обработчик клика по строкам Type для загрузки Equipment
equipmentTree.addEventListener('click', async function (e) {
    const gridItem = e.target.closest('.type-row-text');
    if (gridItem) {
        const typeId = gridItem.dataset.typeId;

        // Определяем родительский элемент
        const typeGroup = gridItem.closest('.type-group');
        const typeBody = typeGroup.querySelector('.type-body');

        // Проверяем, есть ли уже equipment    
        if (typeBody.innerHTML === '') {
            await loadEquipmentData(typeId, typeBody);
            createAddEquipmentRow(typeBody, 2, typeId);
        }

    }
});

// Загружаем данные о оборудовании типа
async function loadEquipmentData(typeId, parentElement) {
    try {

        const response = await fetch(`/equipment/list_full_by_filter/?type_id=${typeId}`);
        let equipmentList = [];
        if (!response.ok) {
            throw new Error(`Ошибка загрузки: ${response.status}`);
        }

        equipmentList = await response.json();

        result = addEquipmentToType(typeId, parentElement, equipmentList);
        return result;

    } catch (error) {
        console.error('Ошибка при загрузке списка шаблонов:', error);
    }
}

// Добавляем Equipment в список и на экран
function addEquipmentToType(typeId, parentElement, equipmentList) {
    // Приводим typeId к числу
    const searchId = parseInt(typeId);
    let type;
    for (const group of equipmentData) {
        // Ищем с приведением типов
        type = group.types.find(t => parseInt(t.id) === searchId);



        if (type && !type.equipment && equipmentList) {
            type.equipment = equipmentList;

            type.equipment.forEach((equipment) => {
                createEquipmentRow(equipment, parentElement, type.id);
            });
            break;
        }
        else if (type && !type.equipment && equipmentList == []) {
            type.equipment = [];
        }
    }

}

// Функция создания строки equipment
function createEquipmentRow(equipment, parentElement, typeId) {
    const equipmentRow = document.createElement('div');
    equipmentRow.className = 'equipment-row';
    parentElement.appendChild(equipmentRow);

    equipmentRow.innerHTML = `
        <div class="equipment-row-text" data-equipment-id="${equipment.id}", data-type-id="${typeId}">
            <p class="equipment-text" style="padding-left: ${2 * 20}px;">
                ${equipment.name}
            </p>
        </div>
        `;

    return equipmentRow;
}




//-------------------------------------------------------------------------------------------------------------------------------------------------------

// Обработчик клика по строкам Equipment
equipmentTree.addEventListener('click', function (e) {
    const gridItem = e.target.closest('.equipment-row-text');
    const gridItemAdd = e.target.closest('.equipment-add-row');
    if (gridItem) {
        const equipmentId = parseInt(gridItem.dataset.equipmentId);
        const typeId = parseInt(gridItem.dataset.typeId);
        select_type_id = typeId;
        
        

        for (const group of equipmentData) {
            // Ищем с приведением типов
            for (const type of group.types) {
                if (type.id == typeId && type.equipment) {
                    equipment = type.equipment.find(e => parseInt(e.id) === equipmentId);
                    showEquipmentParams(equipment);
                }
            }
        }
    }
    else if (gridItemAdd) {
        console.log(gridItemAdd);
        select_type_id = gridItemAdd.dataset.typeId;
        console.log(select_type_id);
        
        showEquipmentParams();
    }

});

//-------------------------------------------------------------------------------------------------------------------------------------------------------

let originalEquipmentData = null;

// Функция для открытия вкладки
function openTab(evt, tabName) {
    const tabcontent = document.querySelectorAll('.tab-content');
    const tabbuttons = document.querySelectorAll('.tab-button');

    // Скрываем все вкладки
    tabcontent.forEach(tab => {
        tab.classList.remove('active');
    });

    // Убираем активный класс у всех кнопок
    tabbuttons.forEach(button => {
        button.classList.remove('active');
    });

    // Показываем выбранную вкладку и активируем кнопку
    document.getElementById(tabName).classList.add('active');
    evt.currentTarget.classList.add('active');
}

let select_equipment_id; //Переменная для сохранения выбранного оборудования


// Функция для отображения данных оборудования в форме
function showEquipmentParams(equipment = null) {
    if (equipment) {
        const container = document.getElementById('equipment-params');

        // Сохраняем оригинальные данные для отмены
        originalEquipmentData = JSON.parse(JSON.stringify(equipment));

        // Устанавливаем ID в dataset
        container.dataset.id = equipment.id;

        // Устанавливаем ID в переменные
        select_equipment_id = equipment.id;

        // Основные параметры
        document.getElementById('paramArt').value = equipment.art || '';
        document.getElementById('paramName').value = equipment.name || '';

        // Заполняем выпадающие списки
        populateCompanySelect(equipment.company_id);
        populateUnitSelect(equipment.unit_id);

        // Характеристики
        const char = equipment.characteristic || {};
        document.getElementById('paramDI').value = char.DI || '';
        document.getElementById('paramDO').value = char.DO || '';
        document.getElementById('paramAI').value = char.AI || '';
        document.getElementById('paramAO').value = char.AO || '';
        document.getElementById('paramRTD').value = char.RTD || '';
        document.getElementById('paramAIR').value = char.AIR || '';
        document.getElementById('paramWT').value = char.WT || '';
        document.getElementById('paramProtocol').value = char.protocol || '';
        document.getElementById('paramPS').value = char.PS || '';
        document.getElementById('paramU').value = char.U || '';
        document.getElementById('paramI').value = char.I || '';
        document.getElementById('paramP').value = char.P || '';
        document.getElementById('paramConnectionType').value = char.type || '';

        // Показываем контейнер
        container.style.display = 'block';

        // Активируем первую вкладку
        openTab({ currentTarget: document.querySelector('.tab-button') }, 'main-tab');
    }
    else {
        const container = document.getElementById('equipment-params');

        // Сохраняем оригинальные данные для отмены
        originalEquipmentData = JSON.parse(JSON.stringify(equipment));

        // Устанавливаем ID в dataset
        container.dataset.id = null;

        // Устанавливаем ID в переменные
        select_equipment_id = 0;        

        // Основные параметры
        document.getElementById('paramArt').value = '';
        document.getElementById('paramName').value = '';

        // Заполняем выпадающие списки
        populateCompanySelect();
        populateUnitSelect();

        // Характеристики        
        document.getElementById('paramDI').value = '';
        document.getElementById('paramDO').value = '';
        document.getElementById('paramAI').value = '';
        document.getElementById('paramAO').value = '';
        document.getElementById('paramRTD').value = '';
        document.getElementById('paramAIR').value = '';
        document.getElementById('paramWT').value = '';
        document.getElementById('paramProtocol').value = '';
        document.getElementById('paramPS').value = '';
        document.getElementById('paramU').value = '';
        document.getElementById('paramI').value = '';
        document.getElementById('paramP').value = '';
        document.getElementById('paramConnectionType').value = '';

        // Показываем контейнер
        container.style.display = 'block';

        // Активируем первую вкладку
        openTab({ currentTarget: document.querySelector('.tab-button') }, 'main-tab');
    }
}


// Функция для заполнения списка компаний
async function populateCompanySelect(selectedCompanyId = null) {
    const select = document.getElementById('paramCompany');

    try {
        const response = await fetch('/company/list/');
        if (!response.ok) throw new Error('Ошибка загрузки компаний');

        const companies = await response.json();
        select.innerHTML = '<option value="">Выберите компанию</option>';

        companies.forEach(company => {
            const option = document.createElement('option');
            option.value = company.id;
            option.textContent = company.short_name;
            if (company.id === selectedCompanyId) {
                option.selected = true;
            }
            select.appendChild(option);
        });

    } catch (error) {
        console.error('Ошибка загрузки компаний:', error);
        select.innerHTML = '<option value="">Ошибка загрузки</option>';
    }
}

// Функция для заполнения списка единиц измерения
async function populateUnitSelect(selectedUnitId = null) {
    const select = document.getElementById('paramUnit');

    try {
        const response = await fetch('/unit/list/');
        if (!response.ok) throw new Error('Ошибка загрузки единиц измерения');

        const units = await response.json();
        select.innerHTML = '<option value="">Выберите единицу измерения</option>';

        units.forEach(unit => {
            const option = document.createElement('option');
            option.value = unit.id;
            option.textContent = unit.short_name;
            if (unit.id === selectedUnitId) {
                option.selected = true;
            }
            select.appendChild(option);
        });

    } catch (error) {
        console.error('Ошибка загрузки единиц измерения:', error);
        select.innerHTML = '<option value="">Ошибка загрузки</option>';
    }
}

// Функция отмены редактирования
function cancelEquipmentEdit() {
    if (originalEquipmentData) {
        showEquipmentParams(originalEquipmentData);
    } else {
        hideEquipmentParams();
    }
}

//-------------------------------------------------------------------------------------------------------------------------------------------------------
// Обработчик клика по строкам Group для разворачивания Type
equipmentTree.addEventListener('click', function (e) {
    const gridItem = e.target.closest('.typeGroup-row-text');

    if (gridItem) {
        // Находим родительский контейнер typeGroup
        const typeGroupGroup = gridItem.closest('.typeGroup-group');
        if (typeGroupGroup) {
            // Находим тело group-body внутри этого контейнера
            const typeGroupBody = typeGroupGroup.querySelector('.typeGroup-body');
            if (typeGroupBody) {
                // Переключаем видимость area-body
                typeGroupBody.style.display = typeGroupBody.style.display === 'none' ? '' : 'none';
            }
        }

        const indicator = gridItem.querySelector('.typeGroup-toggle');
        if (indicator) {
            indicator.textContent = indicator.textContent === '▷' ? '▽' : '▷';
        }
    }
});

// Обработчик клика по строкам Type для разворачивания Equipment
equipmentTree.addEventListener('click', function (e) {
    const gridItem = e.target.closest('.type-row-text');

    if (gridItem) {
        // Находим родительский контейнер type
        const typeGroup = gridItem.closest('.type-group');
        if (typeGroup) {
            // Находим тело group-body внутри этого контейнера
            const typeBody = typeGroup.querySelector('.type-body');
            if (typeBody) {
                // Переключаем видимость area-body
                typeBody.style.display = typeBody.style.display === 'none' ? '' : 'none';
            }
        }

        const indicator = gridItem.querySelector('.type-toggle');
        if (indicator) {
            indicator.textContent = indicator.textContent === '▷' ? '▽' : '▷';
        }
    }
});

//-------------------------------------------------------------------------------------------------------------------------------------------------------

// Сохранить изменения оборудования
async function saveEquipment() {
    // Собираем данные для отправки в формате SEquipmentWithCharacteristicAdd
    const payload = {
        // Основные поля оборудования 
        id: select_equipment_id,
        art: null,
        name: null,
        company_id: null,
        unit_id: null,
        characteristic: null
    };

    // Заполняем основные поля оборудования    
    const art = document.getElementById('paramArt').value;
    const name = document.getElementById('paramName').value;
    const company = document.getElementById('paramCompany').value;
    const unit = document.getElementById('paramUnit').value;    

    payload.type_id = select_type_id;

    payload.art = art || null;
    payload.name = name || null;
    payload.company_id = parseInt(company) || null;
    payload.unit_id = parseInt(unit) || null;    

    // Получаем характеристики
    const characteristics = collectCharacteristics();

    // Добавляем характеристики только если есть данные
    if (characteristics.hasData) {
        characteristics.equipment_id = select_equipment_id;
        payload.characteristic = characteristics.data;
    } else {
        payload.characteristic = null;
    }

    try {
        // Добавляем новое оборудование
        if (select_equipment_id == 0) {
            delete payload.id;
            const response = await fetch('/equipment/add_with_characteristic/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload)
            });

            console.log('Данные для нового оборудования', payload);

            if (!response.ok) {
                throw new Error(`Ошибка добавления: ${response.status}`);
            }

            const result = await response.json();
        }
        // Обновляем оборудование
        else {

            const response = await fetch('/equipment/update_with_characteristic/', {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload)
            });
            console.log('Данные для обновления', payload);           

            if (!response.ok) {
                throw new Error(`Ошибка обновления: ${response.status}`);
            }

            const result = await response.json();
        }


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
    }
}

// Функция для сбора характеристик из формы
function collectCharacteristics() {
    const characteristicData = {};
    let hasCharacteristicData = false;

    // Определяем поля характеристик
    const characteristicFields = [
        { id: 'paramDI', key: 'DI', type: 'number' },
        { id: 'paramDO', key: 'DO', type: 'number' },
        { id: 'paramAI', key: 'AI', type: 'number' },
        { id: 'paramAO', key: 'AO', type: 'number' },
        { id: 'paramRTD', key: 'RTD', type: 'number' },
        { id: 'paramAIR', key: 'AIR', type: 'number' },
        { id: 'paramWT', key: 'WT', type: 'number' },
        { id: 'paramProtocol', key: 'protocol', type: 'text' },
        { id: 'paramPS', key: 'PS', type: 'text' },
        { id: 'paramU', key: 'U', type: 'number' },
        { id: 'paramI', key: 'I', type: 'number' },
        { id: 'paramP', key: 'P', type: 'number' },
        { id: 'paramConnectionType', key: 'type', type: 'text' }
    ];

    characteristicFields.forEach(field => {
        const element = document.getElementById(field.id);
        let value = '';

        if (element) {
            if (element.tagName === 'SELECT') {
                value = element.value;
            } else {
                value = element.value;
            }

            // Обрабатываем значение в зависимости от типа
            if (value !== null && value !== '' && value !== undefined) {
                if (field.type === 'number') {
                    characteristicData[field.key] = Number(value);
                } else {
                    characteristicData[field.key] = value;
                }
                hasCharacteristicData = true;
            } else {
                characteristicData[field.key] = null;
            }
        }
    });

    return {
        data: characteristicData,
        hasData: hasCharacteristicData
    };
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