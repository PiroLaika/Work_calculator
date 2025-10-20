let groupsList = [];
let typesList = [];
let currentGroupId = null;
let currentTypeId = null;
let selectedGroupId = null;

// Загрузка данных при открытии страницы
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

    loadGroups();
});

// Функция для загрузки списка групп с типами
async function loadGroups() {
    try {
        const response = await fetch('/type/group/list_full/');
        if (!response.ok) {
            throw new Error('Ошибка загрузки групп типов');
        }

        groupsList = await response.json();
        displayGroups();

    } catch (error) {
        showError(`Не удалось загрузить список групп: ${error.message}`);
    }
}

// Функция для отображения групп
function displayGroups() {
    const content = document.getElementById('typesContent');
    const loadingMessage = document.getElementById('loadingMessage');
    const errorMessage = document.getElementById('errorMessage');
    const groupsListElement = document.getElementById('groupsList');

    // Скрываем сообщения
    loadingMessage.style.display = 'none';
    errorMessage.style.display = 'none';

    // Показываем контент
    content.style.display = 'grid';

    // Очищаем список групп
    groupsListElement.innerHTML = '';

    if (groupsList.length === 0) {
        groupsListElement.innerHTML = '<div class="no-data">Нет созданных групп</div>';
        return;
    }

    // Добавляем группы в список
    groupsList.forEach(group => {
        const groupItem = document.createElement('li');
        groupItem.className = 'group-item';
        if (group.id === selectedGroupId) {
            groupItem.classList.add('selected');
        }

        groupItem.innerHTML = `
            <div class="group-name">${escapeHtml(group.name)}</div>
            ${group.description ? `<div class="group-description">${escapeHtml(group.description)}</div>` : ''}
            <div class="item-actions">
                <button class="btn btn-edit" onclick="editGroup(${group.id})">Ред.</button>
                <button class="btn btn-delete" onclick="deleteGroup(${group.id})">Удл.</button>
            </div>
        `;

        groupItem.addEventListener('click', (e) => {
            if (!e.target.closest('.item-actions')) {
                selectGroup(group.id);
            }
        });

        groupsListElement.appendChild(groupItem);
    });

    // Если есть выбранная группа, показываем ее типы
    if (selectedGroupId) {
        displayTypesForGroup(selectedGroupId);
    } else if (groupsList.length > 0) {
        // Автоматически выбираем первую группу
        selectGroup(groupsList[0].id);
    }
}

// Функция для выбора группы
function selectGroup(groupId) {
    selectedGroupId = groupId;

    // Обновляем выделение в списке групп
    document.querySelectorAll('.group-item').forEach(item => {
        item.classList.remove('selected');
    });
    document.querySelector(`.group-item[data-group-id="${groupId}"]`)?.classList.add('selected');

    // Показываем типы выбранной группы
    displayTypesForGroup(groupId);
}

// Функция для отображения типов выбранной группы
function displayTypesForGroup(groupId) {
    const typesListElement = document.getElementById('typesList');
    const selectedGroupInfo = document.getElementById('selectedGroupInfo');
    const group = groupsList.find(g => g.id === groupId);

    if (!group) return;

    // Обновляем информацию о выбранной группе
    selectedGroupInfo.textContent = group.name;

    // Очищаем список типов
    typesListElement.innerHTML = '';

    if (!group.types || group.types.length === 0) {
        typesListElement.innerHTML = '<div class="no-data">В этой группе нет типов</div>';
        return;
    }

    // Добавляем типы в список
    group.types.forEach(type => {
        const typeItem = document.createElement('li');
        typeItem.className = 'type-item';

        typeItem.innerHTML = `
            <div class="type-name">${escapeHtml(type.name)}</div>
            ${type.description ? `<div class="type-description">${escapeHtml(type.description)}</div>` : ''}
            <div class="item-actions">
                <button class="btn btn-edit" onclick="editType(${type.id})">Ред.</button>
                <button class="btn btn-delete" onclick="deleteType(${type.id})">Удл.</button>
            </div>
        `;

        typesListElement.appendChild(typeItem);
    });
}

// Функции для работы с группами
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
        await loadGroups();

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
        const response = await fetch('/type/group/delete/', {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id: groupId })
        });

        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }


        await loadGroups();

    } catch (error) {
        alert(`Ошибка при удалении группы: ${error.message}`);
    }
}

function editGroup(groupId) {
    event.stopPropagation();
    openGroupModal(groupId);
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
    groupsList.forEach(group => {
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
        groupSelect.value = selectedGroupId || '';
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
        await loadGroups();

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
        const response = await fetch('/type/delete/', {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id: typeId })
        });

        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }


        await loadGroups();

    } catch (error) {
        alert(`Ошибка при удалении типа: ${error.message}`);
    }
}

function editType(typeId) {
    event.stopPropagation();
    openTypeModal(typeId);
}

// Вспомогательная функция для поиска типа по ID
function findTypeById(typeId) {
    for (const group of groupsList) {
        const type = group.types?.find(t => t.id === typeId);
        if (type) return type;
    }
    return null;
}

// Функция для показа ошибок
function showError(message) {
    const loadingMessage = document.getElementById('loadingMessage');
    const errorMessage = document.getElementById('errorMessage');

    loadingMessage.style.display = 'none';
    errorMessage.style.display = 'block';
    errorMessage.textContent = message;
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