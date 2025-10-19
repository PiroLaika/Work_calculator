// Глобальные переменные для управления компаниями
let companiesList = [];
let currentCompanyId = null;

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


    loadCompanies();
});

// Функция для загрузки списка компаний
async function loadCompanies() {
    try {
        const response = await fetch('/company/list/');
        if (!response.ok) {
            throw new Error('Ошибка загрузки компаний');
        }

        companiesList = await response.json();
        displayCompanies();

    } catch (error) {
        showError(`Не удалось загрузить список компаний: ${error.message}`);
    }
}

// Функция для отображения компаний в таблице
function displayCompanies() {
    const grid = document.getElementById('companiesGrid');
    const loadingMessage = document.getElementById('loadingMessage');
    const errorMessage = document.getElementById('errorMessage');

    // Скрываем сообщения
    loadingMessage.style.display = 'none';
    errorMessage.style.display = 'none';

    // Показываем таблицу
    grid.style.display = 'grid';

    // Очищаем предыдущие данные (кроме заголовков)
    const existingRows = grid.querySelectorAll('.company-row');
    existingRows.forEach(row => row.remove());

    if (companiesList.length === 0) {
        const noDataRow = document.createElement('div');
        noDataRow.className = 'company-row';
        noDataRow.innerHTML = `
            <div class="no-data">Нет данных о компаниях</div>
        `;
        grid.appendChild(noDataRow);
        return;
    }

    // Добавляем компании в таблицу
    companiesList.forEach(company => {
        const row = document.createElement('div');
        row.className = 'company-row';

        row.innerHTML = `
            <div class="company-cell">${escapeHtml(company.short_name)}</div>
            <div class="company-cell">${escapeHtml(company.full_name)}</div>
            <div class="company-cell">${escapeHtml(company.description || '')}</div>
            <div class="company-cell company-actions">
                <button class="btn btn-edit" onclick="openCompanyModal(${company.id})">Редактировать</button>
                <button class="btn btn-delete" onclick="deleteCompany(${company.id})">Удалить</button>
            </div>
        `;

        grid.appendChild(row);
    });
}

// Функция для открытия модального окна компании
function openCompanyModal(companyId = null) {
    currentCompanyId = companyId;

    const modalTitle = document.getElementById('companyModalTitle');
    const shortNameInput = document.getElementById('companyShortName');
    const fullNameInput = document.getElementById('companyFullName');
    const descriptionInput = document.getElementById('companyDescription');

    if (companyId) {
        // Режим редактирования
        modalTitle.textContent = 'Редактировать компанию';
        const company = companiesList.find(c => c.id === companyId);
        if (company) {
            shortNameInput.value = company.short_name;
            fullNameInput.value = company.full_name;
            descriptionInput.value = company.description || '';
        }
    } else {
        // Режим добавления
        modalTitle.textContent = 'Добавить компанию';
        shortNameInput.value = '';
        fullNameInput.value = '';
        descriptionInput.value = '';
    }

    document.getElementById('companyModal').style.display = 'block';
}

// Функция для закрытия модального окна компании
function closeCompanyModal() {
    document.getElementById('companyModal').style.display = 'none';
    currentCompanyId = null;
}

// Функция для сохранения компании
async function saveCompany() {
    const shortName = document.getElementById('companyShortName').value.trim();
    const fullName = document.getElementById('companyFullName').value.trim();
    const description = document.getElementById('companyDescription').value.trim();

    // Валидация
    if (!shortName || !fullName) {
        alert('Пожалуйста, заполните обязательные поля (сокращенное и полное название)');
        return;
    }

    const companyData = {
        short_name: shortName,
        full_name: fullName,
        description: description || null
    };

    try {
        let response;
        let url;

        if (currentCompanyId) {
            // Редактирование существующей компании
            url = '/company/update/';
            companyData.id = currentCompanyId;
            response = await fetch(url, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(companyData)
            });
        } else {
            // Добавление новой компании
            url = '/company/add/';
            response = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(companyData)
            });
        }

        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`Ошибка сохранения: ${response.status} - ${errorText}`);
        }

        const result = await response.json();


        closeCompanyModal();
        await loadCompanies();

    } catch (error) {
        alert(`Ошибка при сохранении компании: ${error.message}`);
    }
}

// Функция для удаления компании
async function deleteCompany(companyId) {
    const company = companiesList.find(c => c.id === companyId);
    if (!company) return;

    if (!confirm(`Вы уверены, что хотите удалить компанию "${company.short_name}"?`)) {
        return;
    }

    try {
        const response = await fetch('/company/delete/', {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ id: companyId })
        });

        if (!response.ok) {
            throw new Error(`Ошибка удаления: ${response.status}`);
        }


        await loadCompanies();

    } catch (error) {
        alert(`Ошибка при удалении компании: ${error.message}`);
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