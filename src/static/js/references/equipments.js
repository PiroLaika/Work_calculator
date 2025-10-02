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
});


async function loadEquipmentData() {
    try {
        const response = await fetch('/equipment/list_full/');

        if (!response.ok) {
            throw new Error(`Ошибка загрузки: ${response.status}`);
        }

        const equipments = await response.json();
        displayEquipmentData(equipments);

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
    const existingRows = grid.querySelectorAll('.grid-row');
    existingRows.forEach(row => row.remove());

    // Добавляем данные
    equipments.forEach(equipment => {
        const row = document.createElement('div');
        row.className = 'grid-row';

        row.innerHTML = `
                    <div class="grid-cell">${escapeHtml(equipment.art)}</div>  
                    <div class="grid-cell">${escapeHtml(equipment.name)}</div>     
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.DI || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.DO || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.AI || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.AO || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.RTD || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.AIR || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.WT || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.protocol || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.PS || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.U || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.I || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.P || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.characteristic?.type || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.company?.short_name || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.unit?.short_name || '')}</div>
                    <div class="grid-cell">${escapeHtml(equipment.type?.name || '')}</div>
                    <div class="grid-cell actions-cell">
                        <button class="btn btn-edit" onclick="editEquipment(${equipment.id})">Редакт.</button>
                        <button class="btn btn-delete" onclick="deleteEquipment(${equipment.id})">Удалить</button>
                    </div>
                `;

        grid.appendChild(row);
    });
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

// Заглушки для функций редактирования и удаления
function editEquipment(id) {
    alert(`Редактирование оборудования ID: ${id}`);
    // Реализация редактирования
}

function deleteEquipment(id) {
    if (confirm(`Вы уверены, что хотите удалить оборудование ID: ${id}?`)) {
        alert(`Удаление оборудования ID: ${id}`);
        // Реализация удаления
    }
}