document.addEventListener('DOMContentLoaded', function () {
    // Основные элементы интерфейса
    const dropdown = document.getElementById('presalesDropdown');
    const detailsContainer = document.getElementById('detailsContainer');
    const calculationName = document.getElementById('calculationName');
    const calculationDescription = document.getElementById('calculationDescription');
    const caseButtonsContainer = document.getElementById('caseButtonsContainer');
    const tag1Container = document.getElementById('tag1Container');
    const currentCaseName = document.getElementById('currentCaseName');
    const tag1TableBody = document.querySelector('#tag1Table tbody');
    const tag1Table = document.getElementById('tag1Table');

    // Элементы модального окна добавления расчета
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


    // Загружаем список расчетов при загрузке страницы
    loadPresalesList();

    // Переменные для хранения значений
    let currentTag1Id = null;


    // Обработчики для модального окна добавления расчета
    addPresaleBtn.addEventListener('click', function () {
        addPresaleModal.style.display = 'block';
    });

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

        if (!name) {
            alert('Пожалуйста, введите название расчета');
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
                    description: description || null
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


    closeTag2Modal.addEventListener('click', function() {
    addTag2Modal.style.display = 'none';
});

cancelTag2Btn.addEventListener('click', function() {
    addTag2Modal.style.display = 'none';
});

submitTag2Btn.addEventListener('click', async function() {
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
    });

    // Обработчик клика по строкам таблицы Tag1 для разворачивания Tag2
    tag1Table.addEventListener('click', function (e) {
        const row = e.target.closest('tr');

        if (row && row.classList.contains('tag1-row')) {
            const tag1Id = row.dataset.tag1Id;
            const tag2Rows = document.querySelectorAll(`tr.tag2-row[data-tag1-id="${tag1Id}"]`);
            const tag2AddRows = document.querySelectorAll(`tr.tag2-add-row[data-tag1-id="${tag1Id}"]`);


            // Переключаем видимость соответствующих Tag2
            tag2Rows.forEach(tag2Row => {
                tag2Row.style.display = tag2Row.style.display === 'none' ? '' : 'none';
            });

            // Переключаем видимость строк добавления Tag2
            tag2AddRows.forEach(addRow => {
                addRow.style.display = addRow.style.display === 'none' ? '' : 'none';
            });

            // Переключаем класс для иконки/индикатора
            const indicator = row.querySelector('.tag1-toggle');
            if (indicator) {
                indicator.textContent = indicator.textContent === '▶' ? '▼' : '▶';
            }

        }
    });

    // Функция для загрузки списка расчетов для выпадающего списка
    async function loadPresalesList() {
        try {
            // Показываем состояние загрузки
            showDropdownLoading();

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

    function showDropdownLoading() {
        dropdown.innerHTML = '';
        const option = document.createElement('option');
        option.value = '';
        option.textContent = 'Загрузка расчетов...';
        option.disabled = true;
        option.selected = true;
        option.classList.add('loading');
        dropdown.appendChild(option);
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
            tag1Container.style.display = 'none';
            return;
        }

        try {
            // Показываем состояние загрузки
            showDetailsLoading(selectedId);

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

    function showDetailsLoading(selectedId) {
        detailsContainer.style.display = 'block';
        tag1Container.style.display = 'none';
        calculationName.textContent = `${selectedId} - Загрузка...`;
        calculationDescription.textContent = '';
        caseButtonsContainer.innerHTML = '<div>Загрузка данных о шкафах...</div>';
        // Добавляем кнопку "+" обратно после очистки контейнера
        caseButtonsContainer.appendChild(addCaseBtn);
    }

    function displayCalculationDetails(data) {
        // Заполняем основную информацию
        calculationName.textContent = `${data.id} - ${data.name}`;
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
                    displayTag1ForCase(caseItem);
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
            tag1Container.style.display = 'none';
        }
    }

    function displayTag1ForCase(caseItem) {
        currentCaseName.textContent = caseItem.short_name;
        tag1TableBody.innerHTML = '';

        if (caseItem.tag1s && caseItem.tag1s.length > 0) {
            caseItem.tag1s.forEach(tag1 => {
                // Добавляем строку Tag1
                const tag1Row = document.createElement('tr');
                tag1Row.className = 'tag1-row';
                tag1Row.dataset.tag1Id = tag1.id;
                tag1Row.innerHTML = `
            <td>${tag1.id}</td>
            <td>
                <span class="tag1-toggle">${ '▶' }</span>
                ${tag1.pos_name || ''}${tag1.description ? ` - ${tag1.description}` : ''}
            </td>                
            <td>${tag1.description || '—'}</td>`;

                tag1TableBody.appendChild(tag1Row);

                // Добавляем строки Tag2 (изначально скрытые)
                if (tag1.tag2s && tag1.tag2s.length > 0) {
                    tag1.tag2s.forEach(tag2 => {
                        const tag2Row = document.createElement('tr');
                        tag2Row.className = 'tag2-row';
                        tag2Row.dataset.tag1Id = tag1.id;
                        tag2Row.style.display = 'none';
                        tag2Row.innerHTML = `
                    <td>${tag2.id}</td>
                    <td>${tag2.pos_name}</td> 
                    <td>${tag2.description || '—'}</td>
                    `;
                        tag1TableBody.appendChild(tag2Row);
                    });
                }

                // Добавляем строку для создания новой зоны tag2 (изначально скрытую)
                const addRowTag2 = document.createElement('tr');
                addRowTag2.className = 'tag2-add-row';
                addRowTag2.dataset.tag1Id = tag1.id;
                addRowTag2.style.display = 'none'; // Скрываем по умолчанию
                addRowTag2.onclick = function () {
                    document.getElementById('addTag2Modal').style.display = 'block';
                    currentTag1Id = tag1.id;
                };
                addRowTag2.innerHTML = '<td colspan="3">+ Добавить новую зону 2</td>';
                tag1TableBody.appendChild(addRowTag2);
            });

            // Добавляем строку для создания новой зоны tag1
            const addRow = document.createElement('tr');
            addRow.id = 'addTag1Row';
            addRow.className = 'add-row';
            addRow.onclick = function () {
                document.getElementById('addTag1Modal').style.display = 'block';
            };
            addRow.innerHTML = '<td colspan="3">+ Добавить новую зону 1</td>';
            tag1TableBody.appendChild(addRow);

            tag1Container.style.display = 'block';
        } else {
            // Обновляем сообщение для пустой таблицы
            tag1TableBody.innerHTML = `
        <tr class="empty-row"><td colspan="3">Нет данных о компонентах</td></tr>
        <tr id="addTag1Row" class="add-row"
            onclick="document.getElementById('addTag1Modal').style.display='block'">
            <td colspan="3">+ Добавить новую зону 1</td>
        </tr>`;
            tag1Container.style.display = 'block';
        }
    }

    function showDetailsError(error) {
        detailsContainer.style.display = 'block';
        tag1Container.style.display = 'none';
        calculationName.textContent = 'Ошибка загрузки';
        calculationDescription.textContent = '';
        caseButtonsContainer.innerHTML = `<div>Ошибка: ${error.message}</div>`;
        // Добавляем кнопку "+" в конец
        caseButtonsContainer.appendChild(addCaseBtn);
    }
});