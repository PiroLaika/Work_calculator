document.addEventListener('DOMContentLoaded', function () {
    // Основные элементы интерфейса
    const dropdown = document.getElementById('presalesDropdown');
    const detailsContainer = document.getElementById('detailsContainer');

    const calculationDescription = document.getElementById('calculationDescription');
    const caseButtonsContainer = document.getElementById('caseButtonsContainer');
    const currentCaseName = document.getElementById('currentCaseName');
    const caseTable = document.getElementById('caseTable');
    const caseTableHeader = document.getElementById('caseTableHeader');
    const caseTableBody = document.getElementById('caseTableBody');

    // Элементы модального окна добавления расчета
    const presetDropdown = document.getElementById('presetsDropdown');
    const addPresaleBtn = document.getElementById('addPresaleBtn');
    const addPresaleModal = document.getElementById('addPresaleModal');
    const closeModal = document.querySelector('.close');
    const cancelPresaleBtn = document.getElementById('cancelPresaleBtn');
    const submitPresaleBtn = document.getElementById('submitPresaleBtn');
    const presaleNameInput = document.getElementById('presaleName');
    const presaleDescriptionInput = document.getElementById('presaleDescription');

    // Элементы модального окна добавления шкафа
    const addCaseBtn = document.getElementById('addCaseBtn');
    const addCaseModal = document.getElementById('addCaseModal');
    const closeCaseModal = document.querySelector('.close-case-modal');
    const cancelCaseBtn = document.getElementById('cancelCaseBtn');
    const submitCaseBtn = document.getElementById('submitCaseBtn');
    const caseShortNameInput = document.getElementById('caseShortName');
    const caseFullNameInput = document.getElementById('caseFullName');

    // Элементы модального окна добавления Area
    const addAreaRow = document.getElementById('addAreaRow');
    const addAreaModal = document.getElementById('addAreaModal');
    const closeAreaModal = document.querySelector('.close-area-modal');
    const cancelAreaBtn = document.getElementById('cancelAreaBtn');
    const submitAreaBtn = document.getElementById('submitAreaBtn');
    const area_pos_nameInput = document.getElementById('area_pos_name');
    const area_nameInput = document.getElementById('area_name');
    const areaDescriptionInput = document.getElementById('areaDescription');

    // Элементы модального окна добавления Set
    const addSetRow = document.getElementById('addSetRow');
    const addSetModal = document.getElementById('addSetModal');
    const closeSetModal = document.querySelector('.close-set-modal');
    const cancelSetBtn = document.getElementById('cancelSetBtn');
    const submitSetBtn = document.getElementById('submitSetBtn');
    const set_pos_nameInput = document.getElementById('set_pos_name');
    const set_nameInput = document.getElementById('set_name');

    // Элементы модального окна добавления Equipment в Set
    const addSetEquipmentRow = document.getElementById('set-equipment-add-row');
    const addSetEquipmentModal = document.getElementById('addSetEquipmentModal');
    const closeSetEquipmentModal = document.querySelector('.close-set-equipment-modal');
    const setEquipmentTableBody = document.getElementById('set-equipment-table-body');
    const closeSetEquipmentBtn = document.querySelector('.close-set-equipment-btn');
    const submitSetEquipmentBtn = document.getElementById('submitSetEquipmentBtn');

    // Загружаем список расчетов при загрузке страницы
    loadPresalesList();

    // Переменные для хранения значений
    let currentAreaId = null;
    let currentCaseId = null;
    let currentSetId = null;

    // Отображает зеленым выбранную страницу в меню
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-menu a');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Обработчики для модального окна добавления расчета
    addPresaleBtn.addEventListener('click', function () {
        addPresaleModal.style.display = 'block';
        loadPresetsList();
    });

    // Функция для загрузки списка шаблонов для выпадающего списка
    async function loadPresetsList() {
        try {

            const response = await fetch('/presets/list/');

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            populatePresetsDropdown(data);

        } catch (error) {
            console.error('Ошибка при загрузке списка шаблонов:', error);
            showPresetsDropdownError(error);
        }
    }
    function populatePresetsDropdown(data) {
        presetDropdown.innerHTML = '';

        // Добавляем первоначальную опцию
        const defaultPresetsOption = document.createElement('option');
        defaultPresetsOption.value = '';
        defaultPresetsOption.textContent = 'Выберите шаблон';
        defaultPresetsOption.disabled = true;
        defaultPresetsOption.selected = true;
        presetDropdown.appendChild(defaultPresetsOption);

        // Сортируем и добавляем расчеты
        data.sort((a, b) => a.id - b.id).forEach(item => {
            const option = document.createElement('option');
            option.value = item.id;
            option.textContent = `${item.name}`;
            option.dataset.description = item.description || '';
            presetDropdown.appendChild(option);
        });
    }

    function showPresetsDropdownError(error) {
        presetDropdown.innerHTML = '';
        const option = document.createElement('option');
        option.value = '';
        option.textContent = 'Ошибка загрузки данных';
        option.disabled = true;
        option.selected = true;
        option.classList.add('error');
        presetDropdown.appendChild(option);
    }

    function closePresaleModal() {
        addPresaleModal.style.display = 'none';
        presaleNameInput.value = '';
        presaleDescriptionInput.value = '';
    }

    closeModal.addEventListener('click', closePresaleModal);
    cancelPresaleBtn.addEventListener('click', closePresaleModal);


    // Отправка формы
    submitPresaleBtn.addEventListener('click', async function () {
        const name = presaleNameInput.value.trim();
        const description = presaleDescriptionInput.value.trim();
        const preset_id = presetDropdown.value;

        if (!name) {
            alert('Пожалуйста, введите название расчета');
            return;
        }

        if (!preset_id) {
            alert('Пожалуйста, выберите шаблон');
            return;
        }

        // Индикатор загрузки
        submitPresaleBtn.disabled = true;
        submitPresaleBtn.textContent = 'Отправка...';

        try {
            const response = await fetch('/presales/add/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    name: name,
                    description: description || null,
                    preset_id: preset_id
                })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.message || 'Ошибка сервера');
            }

            const data = await response.json();
            console.log('Новый расчет добавлен:', data);

            closePresaleModal();
            loadPresalesList();

        } catch (error) {
            console.error('Ошибка при добавлении расчета:', error);
            alert(error.message || 'Произошла ошибка при добавлении расчета');
        } finally {
            submitPresaleBtn.disabled = false;
            submitPresaleBtn.textContent = 'Подтвердить';
        }
    });




    // Обработчики для модального окна добавления шкафа
    addCaseBtn.addEventListener('click', function () {
        addCaseModal.style.display = 'block';
    });

    closeCaseModal.addEventListener('click', function () {
        addCaseModal.style.display = 'none';
    });

    cancelCaseBtn.addEventListener('click', function () {
        addCaseModal.style.display = 'none';
    });

    submitCaseBtn.addEventListener('click', async function () {
        const shortName = caseShortNameInput.value.trim();
        const fullName = caseFullNameInput.value.trim();
        const presaleId = dropdown.value;

        if (!shortName || !fullName) {
            alert('Пожалуйста, заполните все поля');
            return;
        }

        try {
            const response = await fetch('/cases/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    short_name: shortName,
                    full_name: fullName,
                    presale_id: parseInt(presaleId)
                })
            });

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            console.log('Новый шкаф добавлен:', data);

            // Закрываем модальное окно
            addCaseModal.style.display = 'none';

            // Очищаем поля формы
            caseShortNameInput.value = '';
            caseFullNameInput.value = '';

            // Обновляем список шкафов
            if (dropdown.value) {
                const event = new Event('change');
                dropdown.dispatchEvent(event);
            }

        } catch (error) {
            console.error('Ошибка при добавлении шкафа:', error);
            alert('Произошла ошибка при добавлении шкафа');
        }
    });


    // Обработчики для модального окна добавления зоны

    closeAreaModal.addEventListener('click', function () {
        addAreaModal.style.display = 'none';
    });

    cancelAreaBtn.addEventListener('click', function () {
        addAreaModal.style.display = 'none';
    });

    submitAreaBtn.addEventListener('click', async function () {
        const nameArea = area_nameInput.value.trim();
        const posNameArea = area_pos_nameInput.value.trim();
        const descriptionArea = areaDescriptionInput.value.trim();

        if (!nameArea) {
            alert('Пожалуйста, заполните наименование зоны');
            return;
        }
        // Используем сохранённый currentAreaId
        if (!currentAreaId && !currentCaseId) {
            alert('Не выбран родительский компонент (area) или (case)');
            return;
        }

        try {
            let response;
            if (currentCaseId) {
                response = await fetch('/area/add_in_case/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        pos_name: posNameArea,
                        name: nameArea,
                        description: descriptionArea,
                        case_id: parseInt(currentCaseId)
                    })
                });
            }
            else if (currentAreaId) {
                response = await fetch('/area/add_in_area/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        pos_name: posNameArea,
                        name: nameArea,
                        description: descriptionArea,
                        parent_id: parseInt(currentAreaId)
                    })
                });
            }

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            console.log('Новая зона добавлена:', data);

            // Закрываем модальное окно
            addAreaModal.style.display = 'none';

            // Очищаем поля формы
            area_pos_nameInput.value = '';
            area_nameInput.value = '';
            areaDescriptionInput.value = '';

            // Обновляем список шкафов
            if (dropdown.value) {
                const event = new Event('change');
                dropdown.dispatchEvent(event);
            }

        } catch (error) {
            console.error('Ошибка при добавлении зоны:', error);
            alert('Произошла ошибка при добавлении зоны');
        }
    });


    // Обработчики для модального окна добавления set
    closeSetModal.addEventListener('click', function () {
        addSetModal.style.display = 'none';
    });

    cancelSetBtn.addEventListener('click', function () {
        addSetModal.style.display = 'none';
    });

    submitSetBtn.addEventListener('click', async function () {
        const posNameSet = set_pos_nameInput.value.trim();
        const nameSet = set_nameInput.value.trim();

        // Используем сохранённый currentAreaId
        if (!currentAreaId && !currentCaseId) {
            alert('Не выбран родительский компонент (area) или (case)');
            return;
        }

        if (!posNameSet || !nameSet) {
            alert('Пожалуйста, заполните все поля');
            return;
        }

        try {
            let response;
            if (currentCaseId) {
                response = await fetch('/set/add_in_case/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        pos_name: posNameSet,
                        name: nameSet,
                        case_id: parseInt(currentCaseId) // Используем сохранённый ID
                    })
                });
            }
            else if (currentAreaId) {
                response = await fetch('/set/add_in_area/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        pos_name: posNameSet,
                        name: nameSet,
                        area_id: parseInt(currentAreaId), // Используем сохранённый ID
                    })
                });
            }
            else {
                throw new Error(`Ошибка JS`);
            }

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            console.log('Новая сборка добавлена:', data);

            // Закрываем модальное окно
            addSetModal.style.display = 'none';

            // Очищаем поля формы
            set_pos_nameInput.value = '';
            set_nameInput.value = '';

            // Обновляем страницу
            if (dropdown.value) {
                const event = new Event('change');
                dropdown.dispatchEvent(event);
            }

        } catch (error) {
            console.error('Ошибка при добавлении сборки:', error);
            alert('Произошла ошибка при добавлении сборки');
        }
    });


    // Обработчики для модального окна добавления Equipment в Set
    closeSetEquipmentModal.addEventListener('click', function () {
        addSetEquipmentModal.style.display = 'none';
    });

    closeSetEquipmentBtn.addEventListener('click', function () {
        addSetEquipmentModal.style.display = 'none';
    });


    // Функция загрузки данных при открытии модального окна Set Equipment
    function loadEquipmentData() {
        const modal = document.getElementById('addSetEquipmentModal');
        const loadingEl = modal.querySelector('.loading');
        const errorEl = modal.querySelector('.error');
        const tableBody = modal.querySelector('.set-equipment-table-body');

        // Показываем индикатор загрузки
        loadingEl.style.display = 'block';
        errorEl.style.display = 'none';
        setEquipmentTableBody.innerHTML = '';

        // Загрузка данных с сервера
        fetch('/equipment/list_full/')
            .then(response => {
                if (!response.ok) {
                    throw new Error('Ошибка сети: ' + response.status);
                }
                return response.json();
            })
            .then(data => {
                loadingEl.style.display = 'none';

                if (!Array.isArray(data)) {
                    throw new Error('Ожидался массив данных');
                }

                // Очищаем таблицу перед заполнением
                tableBody.innerHTML = '';

                // Заполняем таблицу данными
                data.forEach(item => {
                    const row = document.createElement('div');
                    row.className = 'grid-row';
                    row.dataset.equipmentId = item.id;

                    row.innerHTML = `
                    <div class="grid-cell">${item.id}</div>
                    <div class="grid-cell">${item.art || ''}</div>
                    <div class="grid-cell">${item.company?.short_name || ''}</div>
                    <div class="grid-cell">${item.name || ''}</div>
                    <div class="grid-cell">
                        <input type="number" 
                        class="quantity-input" 
                        min="1" 
                        value="1"
                        data-equipment-id="${item.id}">
                    </div>
                    <div class="grid-cell">${item.unit?.short_name || ''}</div>
                `;

                    // Обработчик выбора строки
                    row.addEventListener('click', function (e) {
                        // Не выделяем строку если клик был на input
                        if (!e.target.classList.contains('quantity-input')) {
                            tableBody.querySelectorAll('.grid-row').forEach(r => {
                                r.classList.remove('selected');
                            });
                            this.classList.add('selected');
                            modal.dataset.selectedEquipmentId = item.id;
                        }
                    });

                    tableBody.appendChild(row);
                });
            })
            .catch(error => {
                loadingEl.style.display = 'none';
                errorEl.style.display = 'block';
                errorEl.textContent = 'Ошибка загрузки данных: ' + error.message;
                console.error('Ошибка:', error);
            });
    }

    // Обработчик кнопки "Добавить" в модальном окне
    document.querySelector('.confirm-add-equipment').addEventListener('click', async function () {
        const submitButton = this;
        const originalButtonText = submitButton.textContent;
        try {
            submitButton.disabled = true;
            submitButton.textContent = 'Добавление...';

            const selectedEquipmentId = addSetEquipmentModal.dataset.selectedEquipmentId;
            if (!selectedEquipmentId) {
                throw new Error('Пожалуйста, выберите оборудование');
            }

            const quantityInput = document.querySelector(`.quantity-input[data-equipment-id="${selectedEquipmentId}"]`);
            const quantity = quantityInput ? parseInt(quantityInput.value) : 1;
            if (isNaN(quantity)) {
                throw new Error('Некорректное количество');
            }

            if (!currentSetId) {
                throw new Error('Не указана текущая сборка');
            }

            const response = await fetch('/set/set_equipment/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    // 'Authorization': 'Bearer YOUR_TOKEN'
                },
                body: JSON.stringify({
                    set_id: parseInt(currentSetId),
                    equipment_id: parseInt(selectedEquipmentId),
                    quantity: quantity
                })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.message || 'Ошибка сервера');
            }

            const data = await response.json();
            console.log('Успешно добавлено:', data);
            addSetEquipmentModal.style.display = 'none';

            // Обновляем страницу
            if (dropdown.value) {
                const event = new Event('change');
                dropdown.dispatchEvent(event);
            }

        } catch (error) {
            console.error('Ошибка:', error);
            alert(error.message || 'Произошла ошибка при добавлении оборудования');
        } finally {
            submitButton.disabled = false;
            submitButton.textContent = originalButtonText;
        }
    });


    /*
    // Закрытие модальных окон при клике вне их
    window.addEventListener('click', function (event) {
        if (event.target === addPresaleModal) {
            addPresaleModal.style.display = 'none';
        }
        if (event.target === addCaseModal) {
            addCaseModal.style.display = 'none';
        }
        if (event.target === addAreaModal) {
            addAreaModal.style.display = 'none';
        }
        if (event.target === addSetModal) {
            addSetModal.style.display = 'none';
        }
    });
    */


    // Обработчик клика по строкам таблицы Area для разворачивания Set
    caseTableBody.addEventListener('click', function (e) {
        const gridItem = e.target.closest('.area-text');

        if (gridItem) {
            // Находим родительский контейнер area-group
            const areaGroup = gridItem.closest('.area-group');
            if (areaGroup) {
                // Находим тело area-body внутри этого контейнера
                const areaBody = areaGroup.querySelector('.area-body');
                if (areaBody) {
                    // Переключаем видимость area-body
                    areaBody.style.display = areaBody.style.display === 'none' ? '' : 'none';
                }
            }

            const indicator = gridItem.querySelector('.area-toggle');
            if (indicator) {
                indicator.textContent = indicator.textContent === '▷' ? '▽' : '▷';
            }
        }
    });

    // Обработчик клика по строкам таблицы set для разворачивания Set equipment

    caseTableBody.addEventListener('click', function (e) {
        const gridItem = e.target.closest('.set-text');

        if (gridItem) {
            // Находим родительский контейнер set-group
            const setGroup = gridItem.closest('.set-group');
            if (setGroup) {
                // Находим тело set-body внутри этого контейнера
                const setBody = setGroup.querySelector('.set-body');
                if (setBody) {
                    // Переключаем видимость set-body
                    setBody.style.display = setBody.style.display === 'none' ? '' : 'none';
                }
            }

            const indicator = gridItem.querySelector('.set-toggle');
            if (indicator) {
                indicator.textContent = indicator.textContent === '▷' ? '▽' : '▷';
            }
        }
    });






    // Функция для загрузки списка расчетов для выпадающего списка
    async function loadPresalesList() {
        try {

            const response = await fetch('/presales/list_basic/');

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
        defaultOption.textContent = 'Выберите расчет';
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

    function showDropdownError(error) {
        dropdown.innerHTML = '';
        const option = document.createElement('option');
        option.value = '';
        option.textContent = 'Ошибка загрузки данных';
        option.disabled = true;
        option.selected = true;
        option.classList.add('error');
        dropdown.appendChild(option);
    }

    // Обработчик изменения выбора
    dropdown.addEventListener('change', async function () {
        const selectedId = this.value;

        if (!selectedId) {
            detailsContainer.style.display = 'none';
            caseTable.style.display = 'none';
            return;
        }

        try {
            // Показываем состояние загрузки

            detailsContainer.style.display = 'block';
            // Загружаем детали расчета через новый эндпоинт
            const response = await fetch(`/presales/get_full/${selectedId}/`);

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            displayCalculationDetails(data);

        } catch (error) {
            console.error('Ошибка при загрузке деталей расчета:', error);
            showDetailsError(error);
        }
    });

    function displayCalculationDetails(data) {
        // Заполняем основную информацию
        calculationDescription.textContent = data.description || 'Описание отсутствует';

        // Заполняем кнопки шкафов
        caseButtonsContainer.innerHTML = '';

        if (data.cases && data.cases.length > 0) {
            data.cases.forEach(caseItem => {
                const button = document.createElement('button');
                button.className = 'case-btn';
                button.textContent = caseItem.short_name;
                button.dataset.caseId = caseItem.id;
                button.dataset.caseName = caseItem.short_name;

                button.addEventListener('click', function () {
                    // Удаляем активный класс у всех кнопок
                    document.querySelectorAll('.case-btn').forEach(btn => {
                        btn.classList.remove('active');
                    });

                    // Добавляем активный класс текущей кнопке
                    this.classList.add('active');

                    // Отображаем area для выбранного шкафа
                    displayCaseTable(caseItem);
                });

                caseButtonsContainer.appendChild(button);
            });

            // Добавляем кнопку "+" в конец
            caseButtonsContainer.appendChild(addCaseBtn);

            // Активируем первую кнопку по умолчанию
            if (caseButtonsContainer.querySelector('.case-btn')) {
                caseButtonsContainer.querySelector('.case-btn').click();
            }
        } else {
            caseButtonsContainer.innerHTML = '<div>Нет данных о шкафах</div>';
            // Добавляем кнопку "+" в конец
            caseButtonsContainer.appendChild(addCaseBtn);
            caseTable.style.display = 'none';
        }
    }


    //Создание таблицы ТЗ

    // Функция создания таблицы
    function displayCaseTable(caseItem) {
        caseTableBody.innerHTML = '';
        let i = 1;
        let level = 0;
        if (!(caseItem.sets && caseItem.sets.length > 0) && !(caseItem.areas && caseItem.areas.length > 0)) {
            // Пустая таблица
            createEmptyTable(caseTableBody, caseItem);
        } else {
            // Обрабатываем sets верхнего уровня
            if (caseItem.sets && caseItem.sets.length > 0) {
                caseItem.sets.forEach(set => {
                    createSetGroup(set, caseTableBody, i, level);
                    i += set.set_equipments ? set.set_equipments.length : 0;
                });
            }
            
            // Добавляем кнопку добавления Set
            createAddSetRow(caseTableBody, caseItem.id, null, level);
            createEmptyRow(caseTableBody); //Создаем пустую строку разделитель
            // Обрабатываем areas
            if (caseItem.areas && caseItem.areas.length > 0) {
                caseItem.areas.forEach(area => {
                    createAreaGroup(area, caseTableBody, i, level);
                    // Обновляем счетчик на основе оборудования в area
                    i = updateCounterFromArea(area, i);
                    
                });
            }
            
            // Добавляем кнопку добавления Area
            createAddAreaRow(caseTableBody, caseItem.id, null, level);
            


        }
        caseTable.style.display = 'block';
    }

    // Функция создания группы Set
    function createSetGroup(set, parentElement, startCounter, level, fullParrentPath = '') {

        const setGroup = document.createElement('div');
        setGroup.className = 'set-group';
        parentElement.appendChild(setGroup);

        // Создаем строку Set
        const setRow = createSetRow(set, fullParrentPath, level);
        setGroup.appendChild(setRow);

        const setBody = document.createElement('div');
        setBody.className = 'set-body';
        setGroup.appendChild(setBody);

        let counter = startCounter;

        // Обрабатываем оборудование внутри set
        if (set.set_equipments && set.set_equipments.length > 0) {
            set.set_equipments.forEach(set_equipment => {
                createSetEquipmentRow(set_equipment, setBody, counter);
                counter++;
            });
        }

        // Добавляем кнопку добавления оборудования
        createAddSetEquipmentRow(setBody, set.id, level + 1);

        return counter;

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

    // Функция создания группы Area
    function createAreaGroup(area, parentElement, startCounter, level, fullParrentPath="") {

        const areaGroup = document.createElement('div');
        areaGroup.className = 'area-group';
        parentElement.appendChild(areaGroup);

        // Создаем строку Area
        const areaRow = createAreaRow(area, level);
        areaGroup.appendChild(areaRow);

        const areaBody = document.createElement('div');
        areaBody.className = 'area-body';
        areaGroup.appendChild(areaBody);

        let counter = startCounter;

        const path = fullParrentPath + (area.pos_name ? area.pos_name + "." : "")
        
        // Обрабатываем sets внутри area
        if (area.sets && area.sets.length > 0) {
            area.sets.forEach(set => {
                createSetGroup(set, areaBody, counter, level + 1, path);
                counter += set.set_equipments ? set.set_equipments.length : 0;
            });
        }
        // Добавляем кнопку добавления Set внутри area
        createAddSetRow(areaBody, null, area.id, level + 1);
        if (area.children && area.children.length > 0) {
            area.children.forEach(childArea => {
                // Передаем areaBody как родительский элемент для дочерних областей
                
                counter = createAreaGroup(childArea, areaBody, counter, level + 1, path);
            });
        }

        // Добавляем кнопку добавления Area внутри area
        createAddAreaRow(areaBody, null, area.id, level + 1);
        return counter;

    }

    // Функция создания строки Area
    function createAreaRow(area, level) {
        const areaRow = document.createElement('div');
        areaRow.className = 'area-row';

        areaRow.innerHTML = `
        <div class="area-check-box cell" data-area-id="${area.id}">
            <label><input type="checkbox" class="area-checkbox"></label>
        </div>
        <div class="area-text" data-area-id="${area.id}">
            <p class="area-row-text" style="padding-left: ${level * 20}px;">
                <span class="area-toggle">▽</span>
                ${area.pos_name || ''}${area.name ? ` - ${area.name}` : ''}
            </p>
        </div>
    `;

        return areaRow;
    }

    // Функция создания строки оборудования
    function createSetEquipmentRow(set_equipment, parentElement, counter) {
        const setEquipmentRow = document.createElement('div');
        setEquipmentRow.className = 'set-equipment-row';
        setEquipmentRow.dataset.setId = set_equipment.set_id || '';
        setEquipmentRow.style.display = 'block';

        setEquipmentRow.innerHTML = `
        <div class="equipment">
            <div class="cell cell-check-box">             
                <label><input type="checkbox" class="set-equipment-checkbox"></label>
            </div>
            <div class="cell num">${counter || ''}</div>
            <div class="cell">${set_equipment.description || ''}</div>
            <div class="cell">${set_equipment.DI || ''}</div>
            <div class="cell">${set_equipment.DO || ''}</div>
            <div class="cell">${set_equipment.AI || ''}</div>
            <div class="cell">${set_equipment.AO || ''}</div>
            <div class="cell">${set_equipment.AIR || ''}</div>
            <div class="cell">${set_equipment.RTD || ''}</div>
            <div class="cell">${set_equipment.WT || ''}</div>
            <div class="cell">${set_equipment.PS || ''}</div>
            <div class="cell">${set_equipment.I || ''}</div>
            <div class="cell">${set_equipment.U || ''}</div>
            <div class="cell">${set_equipment.P || ''}</div>
            <div class="cell">${set_equipment.type || ''}</div>
            <div class="cell">${set_equipment.equipment?.type?.name || ''}</div>
            <div class="cell">${set_equipment.equipment?.art || ''}</div>
            <div class="cell">${set_equipment.equipment?.name || ''}</div>
            <div class="cell">${set_equipment.equipment?.company?.short_name || ''}</div>
            <div class="cell">${set_equipment.quantity || ''}</div>
            <div class="cell">${set_equipment.equipment?.unit?.short_name || ''}</div>
        </div>
        `;

        parentElement.appendChild(setEquipmentRow);
    }

    // Функция создания кнопки добавления Area
    function createAddAreaRow(parentElement, caseId, areaId, level) {
        const addRowGroup = document.createElement('div');
        addRowGroup.className = 'area-add-row-group';

        addRowGroup.innerHTML = `
        <div class="area-add-row-check-box"></div>
        <div id="addAreaRow" class="area-add-row">
            <p class="area-add-row-text" style="padding-left: ${level * 20}px;"><span class="add-plus">+</span> Добавить новую зону</p>
        </div>
        `;

        const addButton = addRowGroup.querySelector('.area-add-row');
        addButton.onclick = () => {
            document.getElementById('addAreaModal').style.display = 'block';
            currentCaseId = caseId;
            currentAreaId = areaId;
        };

        parentElement.appendChild(addRowGroup);
        createEmptyRow(parentElement); //Создаем пустую строку разделитель
    }

    // Функция создания кнопки добавления Set
    function createAddSetRow(parentElement, caseId, areaId, level) {
        const addRowGroup = document.createElement('div');
        addRowGroup.className = 'set-add-row-group';

        addRowGroup.innerHTML = `
        <div class="set-add-row-check-box"></div>
        <div class="set-add-row" data-case-id="${caseId || ''}" 
             data-area-id="${areaId || ''}">
            <p class="set-add-row-text" style="padding-left: ${level * 20}px;"><span class="add-plus">+</span> Добавить новую сборку</p>
        </div>
        `;
        
        const addButton = addRowGroup.querySelector('.set-add-row');
        addButton.onclick = (e) => {
            e.stopPropagation();
            document.getElementById('addSetModal').style.display = 'block';
            currentCaseId = caseId;
            currentAreaId = areaId;
        };

        parentElement.appendChild(addRowGroup);
    }

    // Функция создания кнопки добавления оборудования
    function createAddSetEquipmentRow(parentElement, setId, level) {
        const addRowGroup = document.createElement('div');
        addRowGroup.className = 'set-equipment-add-row-group';

        addRowGroup.innerHTML = `
        <div class="set-equipment-add-row-check-box"></div>
        <div id="set-equipment-add-row" class="set-equipment-add-row" 
             data-set-id="${setId}">
            <p class="set-equipment-add-row-text" style="padding-left: ${level * 20}px;"><span class="add-plus">+</span> Добавить новое оборудование</p>
        </div>
        `;

        const addButton = addRowGroup.querySelector('.set-equipment-add-row');
        addButton.onclick = (e) => {
            e.stopPropagation();
            document.getElementById('addSetEquipmentModal').style.display = 'block';
            currentSetId = setId;
            loadEquipmentData();
        };

        parentElement.appendChild(addRowGroup);
    }

    // Функция для пустой таблицы
    function createEmptyTable(parentElement, caseItem) {
        const emptyGroup = document.createElement('div');
        emptyGroup.className = 'empty-row-group';
        emptyGroup.innerHTML = `
        <div class="empty-row-check-box"></div>
        <div class="empty-row">
            <p class="empty-row-text">Нет данных о компонентах</p>
        </div>
        `;
        parentElement.appendChild(emptyGroup);

        createAddSetRow(parentElement, caseItem.id, null);
        createAddAreaRow(parentElement, caseItem.id, null);
    }

    // Функция строки разделителя
    function createEmptyRow(parentElement) {
        const emptyRow = document.createElement('div');
        emptyRow.className = 'empty-row-group';       
        parentElement.appendChild(emptyRow);
    }

    // Вспомогательная функция для подсчета оборудования в area
    function updateCounterFromArea(area, startCounter) {
        let counter = startCounter;

        if (area.sets && area.sets.length > 0) {
            area.sets.forEach(set => {
                counter += set.set_equipments ? set.set_equipments.length : 0;
            });
        }

        return counter;
    }

    function showDetailsError(error) {
        detailsContainer.style.display = 'block';
        caseTable.style.display = 'none';
        calculationDescription.textContent = '';
        caseButtonsContainer.innerHTML = `<div>Ошибка: ${error.message}</div>`;
        // Добавляем кнопку "+" в конец
        caseButtonsContainer.appendChild(addCaseBtn);
    }

});