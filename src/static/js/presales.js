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

    // Элементы модального окна добавления Tag1
    const addTag1Row = document.getElementById('addTag1Row');
    const addTag1Modal = document.getElementById('addTag1Modal');
    const closeTag1Modal = document.querySelector('.close-tag1-modal');
    const cancelTag1Btn = document.getElementById('cancelTag1Btn');
    const submitTag1Btn = document.getElementById('submitTag1Btn');
    const tag1_pos_nameInput = document.getElementById('tag1_pos_name');
    const tag1DescriptionInput = document.getElementById('tag1Description');

    // Элементы модального окна добавления Tag2
    const addTag2Row = document.getElementById('addTag2Row');
    const addTag2Modal = document.getElementById('addTag2Modal');
    const closeTag2Modal = document.querySelector('.close-tag2-modal');
    const cancelTag2Btn = document.getElementById('cancelTag2Btn');
    const submitTag2Btn = document.getElementById('submitTag2Btn');
    const tag2_pos_nameInput = document.getElementById('tag2_pos_name');
    const tag2DescriptionInput = document.getElementById('tag2Description');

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
    let currentTag1Id = null;
    let currentTag2Id = null;
    let currentSetId = null;



    // Обработчики для модального окна добавления расчета
    addPresaleBtn.addEventListener('click', function () {
        addPresaleModal.style.display = 'block';
        loadPresetsList();
    });

    // Функция для загрузки списка шаблонов для выпадающего списка
    async function loadPresetsList() {
        try {

            const response = await fetch('http://127.0.0.1:8000/preset/list/');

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
            const response = await fetch('http://127.0.0.1:8000/presales/add/', {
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
            const response = await fetch('http://127.0.0.1:8000/cases/add/', {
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


    // Обработчики для модального окна добавления tag1

    closeTag1Modal.addEventListener('click', function () {
        addTag1Modal.style.display = 'none';
    });

    cancelTag1Btn.addEventListener('click', function () {
        addTag1Modal.style.display = 'none';
    });

    submitTag1Btn.addEventListener('click', async function () {
        const posNameTag1 = tag1_pos_nameInput.value.trim();
        const descriptionTag1 = tag1DescriptionInput.value.trim();
        const caseId = document.querySelector('.case-btn.active')?.dataset.caseId;

        if (!posNameTag1) {
            alert('Пожалуйста, заполните позиционное обозначение');
            return;
        }

        try {
            const response = await fetch('http://127.0.0.1:8000/tag1/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    pos_name: posNameTag1,
                    description: descriptionTag1,
                    case_id: parseInt(caseId)
                })
            });

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            console.log('Новая зона добавлена:', data);

            // Закрываем модальное окно
            addTag1Modal.style.display = 'none';

            // Очищаем поля формы
            tag1_pos_nameInput.value = '';
            tag1DescriptionInput.value = '';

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

    // Обработчики для модального окна добавления tag2
    closeTag2Modal.addEventListener('click', function () {
        addTag2Modal.style.display = 'none';
    });

    cancelTag2Btn.addEventListener('click', function () {
        addTag2Modal.style.display = 'none';
    });

    submitTag2Btn.addEventListener('click', async function () {
        const posNameTag2 = tag2_pos_nameInput.value.trim();
        const descriptionTag2 = tag2DescriptionInput.value.trim();

        // Используем сохранённый currentTag1Id вместо tag1.id
        if (!currentTag1Id) {
            alert('Не выбран родительский компонент (tag1)');
            return;
        }

        if (!posNameTag2) {
            alert('Пожалуйста, заполните позиционное обозначение');
            return;
        }

        try {
            const response = await fetch('http://127.0.0.1:8000/tag2/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    pos_name: posNameTag2,
                    description: descriptionTag2,
                    tag1_id: parseInt(currentTag1Id) // Используем сохранённый ID
                })
            });

            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }

            const data = await response.json();
            console.log('Новая зона 2 добавлена:', data);

            // Закрываем модальное окно
            addTag2Modal.style.display = 'none';

            // Очищаем поля формы
            tag2_pos_nameInput.value = '';
            tag2DescriptionInput.value = '';

            // Обновляем список шкафов
            if (dropdown.value) {
                const event = new Event('change');
                dropdown.dispatchEvent(event);
            }

        } catch (error) {
            console.error('Ошибка при добавлении зоны 2:', error);
            alert('Произошла ошибка при добавлении зоны 2');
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

        // Используем сохранённый currentTag2Id
        if (!currentTag2Id) {
            alert('Не выбран родительский компонент (tag2)');
            return;
        }

        if (!posNameSet || !nameSet) {
            alert('Пожалуйста, заполните все поля');
            return;
        }

        try {
            const response = await fetch('http://127.0.0.1:8000/set/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    pos_name: posNameSet,
                    name: nameSet,
                    tag2_id: parseInt(currentTag2Id) // Используем сохранённый ID
                })
            });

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
        fetch('http://127.0.0.1:8000/equipment/list_full/')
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
        try {
            const submitButton = this;
            const originalButtonText = submitButton.textContent;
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

            const response = await fetch('http://127.0.0.1:8000/set_equipment/add/', {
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
        if (event.target === addTag1Modal) {
            addTag1Modal.style.display = 'none';
        }
        if (event.target === addTag2Modal) {
            addTag2Modal.style.display = 'none';
        }
        if (event.target === addSetModal) {
            addSetModal.style.display = 'none';
        }
    });
    */


    // Обработчик клика по строкам таблицы Tag1 для разворачивания Tag2

    caseTableBody.addEventListener('click', function (e) {
        const gridItem = e.target.closest('.tag1-text');

        if (gridItem) {
            // Находим родительский контейнер tag1-group
            const tag1Group = gridItem.closest('.tag1-group');
            if (tag1Group) {
                // Находим тело tag1-body внутри этого контейнера
                const tag1Body = tag1Group.querySelector('.tag1-body');
                if (tag1Body) {
                    // Переключаем видимость tag1-body
                    tag1Body.style.display = tag1Body.style.display === 'none' ? '' : 'none';
                }
            }

            const indicator = gridItem.querySelector('.tag1-toggle');
            if (indicator) {
                indicator.textContent = indicator.textContent === '▷' ? '▽' : '▷';
            }
        }
    });

    // Обработчик клика по строкам таблицы Tag2 для разворачивания Set

    caseTableBody.addEventListener('click', function (e) {
        const gridItem = e.target.closest('.tag2-text');

        if (gridItem) {
            // Находим родительский контейнер tag2-group
            const tag2Group = gridItem.closest('.tag2-group');
            if (tag2Group) {
                // Находим тело tag2-body внутри этого контейнера
                const tag2Body = tag2Group.querySelector('.tag2-body');
                if (tag2Body) {
                    // Переключаем видимость tag2-body
                    tag2Body.style.display = tag2Body.style.display === 'none' ? '' : 'none';
                }
            }

            const indicator = gridItem.querySelector('.tag2-toggle');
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

            const response = await fetch('http://127.0.0.1:8000/presales/list/');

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
            const response = await fetch(`http://127.0.0.1:8000/presales/get/${selectedId}/`);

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

                    // Отображаем Tag1 для выбранного шкафа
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

    // Функция создания таблицы
    function displayCaseTable(caseItem) {
        //currentCaseName.textContent = caseItem.short_name;
        caseTableBody.innerHTML = '';

        // Создаем строку Tag1
        if (caseItem.tag1s && caseItem.tag1s.length > 0) {
            caseItem.tag1s.forEach(tag1 => {

                const tag1Group = document.createElement('div');
                tag1Group.className = 'tag1-group';
                caseTableBody.appendChild(tag1Group);

                const tag1Row = document.createElement('div');
                tag1Row.className = 'tag1-row';
                tag1Group.appendChild(tag1Row);

                const tag1CheckBox = document.createElement('div');
                tag1CheckBox.className = 'tag1-check-box cell';
                tag1CheckBox.dataset.tag1Id = tag1.id;
                tag1CheckBox.innerHTML = `
                    <label>
                        <input type="checkbox" class="tag1-checkbox">
                    </label>
                `;
                tag1Row.appendChild(tag1CheckBox);

                const tag1Text = document.createElement('div');
                tag1Text.className = 'tag1-text';
                tag1Text.dataset.tag1Id = tag1.id;
                tag1Text.innerHTML = `
                        <p class="tag1-row-text">
                        <span class="tag1-toggle">▽</span>
                        ${tag1.pos_name || ''}${tag1.description ? ` - ${tag1.description}` : ''}
                        </p>
                    `;
                tag1Row.appendChild(tag1Text);

                const tag1Body = document.createElement('div');
                tag1Body.className = 'tag1-body';
                tag1Group.appendChild(tag1Body);

                // Создаем строки Tag2 
                if (tag1.tag2s && tag1.tag2s.length > 0) {
                    tag1.tag2s.forEach(tag2 => {

                        const tag2Group = document.createElement('div');
                        tag2Group.className = 'tag2-group';
                        tag1Body.appendChild(tag2Group);

                        const tag2Row = document.createElement('div');
                        tag2Row.className = 'tag2-row';
                        tag2Group.appendChild(tag2Row);

                        const tag2CheckBox = document.createElement('div');
                        tag2CheckBox.className = 'tag2-check-box cell';
                        tag2CheckBox.dataset.tag2Id = tag2.id;
                        tag2CheckBox.innerHTML = `
                            <label>
                                <input type="checkbox" class="tag2-checkbox">
                            </label>
                        `;
                        tag2Row.appendChild(tag2CheckBox);

                        const tag2Text = document.createElement('div');
                        tag2Text.className = 'tag2-text';
                        tag2Text.dataset.tag2Id = tag2.id;
                        tag2Text.innerHTML = `
                        <p class="tag2-row-text">
                        <span class="tag2-toggle">▽</span>
                        ${tag2.pos_name || ''}${tag2.description ? ` - ${tag2.description}` : ''}
                        </p>
                    `;
                        tag2Row.appendChild(tag2Text);

                        const tag2Body = document.createElement('div');
                        tag2Body.className = 'tag2-body';
                        tag2Group.appendChild(tag2Body);

                        // Создаем строки Set
                        var i = 1
                        if (tag2.sets && tag2.sets.length > 0) {
                            tag2.sets.forEach(set => {

                                const setGroup = document.createElement('div');
                                setGroup.className = 'set-group';
                                tag2Body.appendChild(setGroup);

                                const setRow = document.createElement('div');
                                setRow.className = 'set-row';
                                setGroup.appendChild(setRow);

                                const setCheckBox = document.createElement('div');
                                setCheckBox.className = 'set-check-box cell';
                                setCheckBox.dataset.setId = set.id;
                                setCheckBox.innerHTML = `
                                    <label>
                                        <input type="checkbox" class="set-checkbox">
                                    </label>
                                `;
                                setRow.appendChild(setCheckBox);

                                const setText = document.createElement('div');
                                setText.className = 'set-text';
                                setText.dataset.setId = set.id;
                                setText.innerHTML = `
                                    <p class="set-row-text">
                                        <span class="set-toggle">▽</span>
                                        ${tag1.pos_name ? `${tag1.pos_name}.` : ''}${tag2.pos_name ? `${tag2.pos_name}.` : ''}${set.pos_name || ''}${set.name ? ` - ${set.name}` : ''}
                                    </p>
                                `;
                                setRow.appendChild(setText);

                                const setBody = document.createElement('div');
                                setBody.className = 'set-body';
                                setGroup.appendChild(setBody);

                                // Создаем строки Set_equipment 
                                if (set.set_equipments && set.set_equipments.length > 0) {
                                    set.set_equipments.forEach(set_equipment => {
                                        const setEquipmentRow = document.createElement('div');
                                        setEquipmentRow.className = 'set-equipment-row';
                                        setEquipmentRow.dataset.setId = set.id;
                                        setEquipmentRow.style.display = 'block';

                                        setEquipmentRow.innerHTML = `
                                            <div class="equipment">
                                                <div class="cell cell-check-box">             
                                                    <label>
                                                        <input type="checkbox" class="set-equipment-checkbox">
                                                    </label>
                                                </div>
                                                <div class="cell num">${i || ''}</div>
                                                <div class="cell"></div>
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
                                                <div class="cell">${set_equipment.equipment.type.name || ''}</div>
                                                <div class="cell">${set_equipment.equipment.art || ''}</div>
                                                <div class="cell">${set_equipment.equipment.name || ''}</div>
                                                <div class="cell">${set_equipment.equipment.company.short_name || ''}</div>
                                                <div class="cell">${set_equipment.quantity || ''}</div>
                                                <div class="cell">${set_equipment.equipment.unit.short_name || ''}</div>
                                                
                                        </div>
                                        `;
                                        i = i + 1; // Увеличение счетчика
                                        setBody.appendChild(setEquipmentRow);
                                    });
                                }

                                // Строка добавления Set_equipment

                                const addRowSetEquipmentGroup = document.createElement('div');
                                addRowSetEquipmentGroup.className = 'set-equipment-add-row-group';
                                setBody.appendChild(addRowSetEquipmentGroup);

                                const addRowSetEquipmentCheckBox = document.createElement('div');
                                addRowSetEquipmentCheckBox.className = 'set-equipment-add-row-check-box';
                                addRowSetEquipmentGroup.appendChild(addRowSetEquipmentCheckBox);

                                const addRowSetEquipmentText = document.createElement('div');
                                addRowSetEquipmentText.id = 'set-equipment-add-row';
                                addRowSetEquipmentText.className = 'set-equipment-add-row';
                                addRowSetEquipmentText.dataset.setId = set.id;
                                addRowSetEquipmentText.style.display = 'block';
                                addRowSetEquipmentText.onclick = (e) => {
                                    e.stopPropagation();
                                    document.getElementById('addSetEquipmentModal').style.display = 'block';
                                    currentSetId = set.id;
                                    loadEquipmentData();
                                };
                                addRowSetEquipmentText.innerHTML = '<p class="set-equipment-add-row-text">+ Добавить новое оборудование</p>';
                                addRowSetEquipmentGroup.appendChild(addRowSetEquipmentText);

                            });
                        }

                        // Строка добавления Set

                        const addRowSetGroup = document.createElement('div');
                        addRowSetGroup.className = 'set-add-row-group';
                        tag2Body.appendChild(addRowSetGroup);

                        const addRowSetCheckBox = document.createElement('div');
                        addRowSetCheckBox.className = 'set-add-row-check-box';
                        addRowSetGroup.appendChild(addRowSetCheckBox);

                        const addRowSetText = document.createElement('div');
                        addRowSetText.className = 'set-add-row';
                        addRowSetText.dataset.tag2Id = tag2.id;
                        addRowSetText.style.display = 'block';
                        addRowSetText.onclick = (e) => {
                            e.stopPropagation();
                            document.getElementById('addSetModal').style.display = 'block';
                            currentTag2Id = tag2.id;
                        };
                        addRowSetText.innerHTML = '<p class="set-add-row-text">+ Добавить новую сборку</p>';
                        addRowSetGroup.appendChild(addRowSetText);
                    });
                }

                // Строка добавления Tag2

                const addRowTag2Group = document.createElement('div');
                addRowTag2Group.className = 'tag2-add-row-group';
                tag1Body.appendChild(addRowTag2Group);

                const addRowTag2CheckBox = document.createElement('div');
                addRowTag2CheckBox.className = 'tag2-add-row-check-box';
                addRowTag2Group.appendChild(addRowTag2CheckBox);

                const addRowTag2Text = document.createElement('div');
                addRowTag2Text.className = 'tag2-add-row';
                addRowTag2Text.dataset.tag1Id = tag1.id;
                addRowTag2Text.style.display = 'block';
                addRowTag2Text.onclick = (e) => {
                    e.stopPropagation();
                    document.getElementById('addTag2Modal').style.display = 'block';
                    currentTag1Id = tag1.id;
                };
                addRowTag2Text.innerHTML = '<p class="tag2-add-row-text">+ Добавить новую зону 2</p>';
                addRowTag2Group.appendChild(addRowTag2Text);
            });


            // Строка добавления Tag1

            const addRowTag1Group = document.createElement('div');
            addRowTag1Group.className = 'tag1-add-row-group';
            caseTableBody.appendChild(addRowTag1Group);

            const addRowTag1CheckBox = document.createElement('div');
            addRowTag1CheckBox.className = 'tag1-add-row-check-box';
            addRowTag1Group.appendChild(addRowTag1CheckBox);

            const addRowText = document.createElement('div');
            addRowText.id = 'addTag1Row';
            addRowText.className = 'tag1-add-row';
            addRowText.onclick = () => {
                document.getElementById('addTag1Modal').style.display = 'block';
            };
            addRowText.innerHTML = '<p class="tag1-add-row-text">+ Добавить новую зону 1</p>';
            addRowTag1Group.appendChild(addRowText);

            caseTable.style.display = 'block';
        } else {
            // Пустая таблица

            const emptyGroup = document.createElement('div');
            emptyGroup.className = 'empty-row-group';
            caseTableBody.appendChild(emptyGroup);

            const emptyCheckBox = document.createElement('div');
            emptyCheckBox.className = 'empty-row-check-box';
            emptyGroup.appendChild(emptyCheckBox);

            const emptyText = document.createElement('div');
            emptyText.className = 'empty-row';
            emptyText.innerHTML = `
            <p class="empty-row-text">Нет данных о компонентах</p>`;
            emptyGroup.appendChild(emptyText);

            const addRowTag1Group = document.createElement('div');
            addRowTag1Group.className = 'tag1-add-row-group';
            caseTableBody.appendChild(addRowTag1Group);

            const addRowTag1CheckBox = document.createElement('div');
            addRowTag1CheckBox.className = 'tag1-add-row-check-box';
            addRowTag1Group.appendChild(addRowTag1CheckBox);

            const addRowText = document.createElement('div');
            addRowText.id = 'addTag1Row';
            addRowText.className = 'tag1-add-row';
            addRowText.onclick = () => {
                document.getElementById('addTag1Modal').style.display = 'block';
            };
            addRowText.innerHTML = '<p class="tag1-add-row-text">+ Добавить новую зону 1</p>';
            addRowTag1Group.appendChild(addRowText);

            caseTable.style.display = 'block';
        }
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