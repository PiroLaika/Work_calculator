document.addEventListener('DOMContentLoaded', function () {

    // Основные элементы интерфейса
    const dropdown = document.getElementById('presetsDropdown');

    // Элементы модального окна добавления пресета
    const addPresetBtn = document.getElementById('addPresetBtn');
    const addPresetModal = document.getElementById('addPresetModal');
    const closePresetModal = document.querySelector('.close-preset-modal');
    const cancelPresetBtn = document.getElementById('cancelPresetBtn');
    const submitPresetBtn = document.getElementById('submitPresetBtn');
    const presetNameInput = document.getElementById('presetName');
    const presetDescriptionInput = document.getElementById('presetDescription');


    // Загружаем список пресетов при загрузке страницы
    loadPresetsList();

    // Отображает зеленым выбранную страницу в меню
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-menu a');
    const navPatternsLinks = document.querySelectorAll('.nav-patterns-menu a');

    navLinks.forEach(link => {
        const linkHref = link.getAttribute('href');

        // Для ссылки "Шаблоны" - проверяем если путь содержит /patterns/
        if (linkHref === '/pages/patterns/presets' && currentPath.includes('/patterns/')) {
            link.classList.add('active');
        }
        // Для остальных ссылок - точное совпадение
        else if (linkHref === currentPath) {
            link.classList.add('active');
        }
    });

    navPatternsLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Обработчики для модального окна добавления пресета
    addPresetBtn.addEventListener('click', function () {
        addPresetModal.style.display = 'block';
    });

    closePresetModal.addEventListener('click', function () {
        addPresetModal.style.display = 'none';
    });

    cancelPresetBtn.addEventListener('click', function () {
        addPresetModal.style.display = 'none';
    });

    submitPresetBtn.addEventListener('click', async function () {
        const name = presetNameInput.value.trim();
        const description = presetDescriptionInput.value.trim();

        if (!name) {
            alert('Пожалуйста, заполните название пресета');
            return;
        }

        try {
            const response = await fetch('/preset/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    name: name,
                    description: description
                })
            });

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            console.log('Новый пресет добавлен:', data);

            // Закрываем модальное окно
            addPresetModal.style.display = 'none';

            // Очищаем поля формы
            presetNameInput.value = '';
            presetDescriptionInput.value = '';

            // Обновляем список пресетов
            if (dropdown.value) {
                const event = new Event('change');
                dropdown.dispatchEvent(event);
            }

        } catch (error) {
            console.error('Ошибка при добавлении прескта:', error);
            alert('Произошла ошибка при добавлении пресета');
        }
    });

    // Функция для загрузки списка расчетов для выпадающего списка
    async function loadPresetsList() {
        try {

            const response = await fetch('/presets/list/');

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            populateDropdown(data);

        } catch (error) {
            console.error('Ошибка при загрузке списка расчетов:', error);
            showDropdownError(error);
        }
    }

    function populateDropdown(data) {
        dropdown.innerHTML = '';

        // Добавляем первоначальную опцию
        const defaultOption = document.createElement('option');
        defaultOption.value = '';
        defaultOption.textContent = 'Выберите пресет';
        defaultOption.disabled = true;
        defaultOption.selected = true;
        dropdown.appendChild(defaultOption);

        // Сортируем и добавляем расчеты
        data.sort((a, b) => a.id - b.id).forEach(item => {
            const option = document.createElement('option');
            option.value = item.id;
            option.textContent = `${item.id} - ${item.name}`;
            option.dataset.description = item.description || '';
            dropdown.appendChild(option);
        });
    }

});