// Глобальные переменные для управления единицами измерения
let unitsList = [];
let currentUnitId = null;

// Загрузка данных при открытии страницы
document.addEventListener('DOMContentLoaded', function() {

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


    loadUnits();
});

// Функция для загрузки списка единиц измерения
async function loadUnits() {
    try {
        const response = await fetch('/unit/list/');
        if (!response.ok) {
            throw new Error('Ошибка загрузки единиц измерения');
        }
        
        unitsList = await response.json();
        displayUnits();
        
    } catch (error) {
        showError(`Не удалось загрузить список единиц измерения: ${error.message}`);
    }
}

// Функция для отображения единиц измерения в таблице
function displayUnits() {
    const grid = document.getElementById('unitsGrid');
    const loadingMessage = document.getElementById('loadingMessage');
    const errorMessage = document.getElementById('errorMessage');

    // Скрываем сообщения
    loadingMessage.style.display = 'none';
    errorMessage.style.display = 'none';

    // Показываем таблицу
    grid.style.display = 'grid';

    // Очищаем предыдущие данные (кроме заголовков)
    const existingRows = grid.querySelectorAll('.unit-row');
    existingRows.forEach(row => row.remove());

    if (unitsList.length === 0) {
        const noDataRow = document.createElement('div');
        noDataRow.className = 'unit-row';
        noDataRow.innerHTML = `
            <div class="no-data">Нет данных о единицах измерения</div>
        `;
        grid.appendChild(noDataRow);
        return;
    }

    // Добавляем единицы измерения в таблицу
    unitsList.forEach(unit => {
        const row = document.createElement('div');
        row.className = 'unit-row';
        
        row.innerHTML = `
            <div class="unit-cell">${escapeHtml(unit.short_name)}</div>
            <div class="unit-cell">${escapeHtml(unit.full_name)}</div>
            <div class="unit-cell unit-actions">
                <button class="btn btn-edit" onclick="openUnitModal(${unit.id})">Редактировать</button>
                <button class="btn btn-delete" onclick="deleteUnit(${unit.id})">Удалить</button>
            </div>
        `;
        
        grid.appendChild(row);
    });
}

// Функция для открытия модального окна единицы измерения
function openUnitModal(unitId = null) {
    currentUnitId = unitId;
    
    const modalTitle = document.getElementById('unitModalTitle');
    const shortNameInput = document.getElementById('unitShortName');
    const fullNameInput = document.getElementById('unitFullName');
    
    if (unitId) {
        // Режим редактирования
        modalTitle.textContent = 'Редактировать единицу измерения';
        const unit = unitsList.find(u => u.id === unitId);
        if (unit) {
            shortNameInput.value = unit.short_name;
            fullNameInput.value = unit.full_name;
        }
    } else {
        // Режим добавления
        modalTitle.textContent = 'Добавить единицу измерения';
        shortNameInput.value = '';
        fullNameInput.value = '';
    }
    
    document.getElementById('unitModal').style.display = 'block';
}

// Функция для закрытия модального окна единицы измерения
function closeUnitModal() {
    document.getElementById('unitModal').style.display = 'none';
    currentUnitId = null;
}

// Функция для сохранения единицы измерения
async function saveUnit() {
    const shortName = document.getElementById('unitShortName').value.trim();
    const fullName = document.getElementById('unitFullName').value.trim();
    
    // Валидация
    if (!shortName || !fullName) {
        alert('Пожалуйста, заполните обязательные поля (сокращенное и полное название)');
        return;
    }
    
    const unitData = {
        short_name: shortName,
        full_name: fullName
    };
    
    try {
        let response;
        let url;
        
        if (currentUnitId) {
            // Редактирование существующей единицы измерения
            url = '/unit/update/';
            unitData.id = currentUnitId;
            response = await fetch(url, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(unitData)
            });
        } else {
            // Добавление новой единицы измерения
            url = '/unit/add/';
            response = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(unitData)
            });
        }
        
        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`Ошибка сохранения: ${response.status} - ${errorText}`);
        }
        
        const result = await response.json();
        

        closeUnitModal();
        await loadUnits();
        
    } catch (error) {
        alert(`Ошибка при сохранении единицы измерения: ${error.message}`);
    }
}

// Функция для удаления единицы измерения
async function deleteUnit(unitId) {
    const unit = unitsList.find(u => u.id === unitId);
    if (!unit) return;
    
    if (!confirm(`Вы уверены, что хотите удалить единицу измерения "${unit.short_name}"?`)) {
        return;
    }
    
    try {
        const response = await fetch(`/unit/delete/${unitId}/`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            }            
        });
        
        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }
        
        alert('Единица измерения успешно удалена!');
        await loadUnits();
        
    } catch (error) {
        alert(`Ошибка при удалении единицы измерения: ${error.message}`);
    }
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