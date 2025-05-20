document.addEventListener('DOMContentLoaded', function() {
    const dropdown = document.getElementById('presalesDropdown');
    const detailsContainer = document.getElementById('detailsContainer');
    const calculationName = document.getElementById('calculationName');
    const calculationDescription = document.getElementById('calculationDescription');
    const casesTableBody = document.querySelector('#casesTable tbody');
    const addPresaleBtn = document.getElementById('addPresaleBtn');
    const addPresaleModal = document.getElementById('addPresaleModal');
    const closeModal = document.querySelector('.close');
    const cancelPresaleBtn = document.getElementById('cancelPresaleBtn');
    const submitPresaleBtn = document.getElementById('submitPresaleBtn');
    const presaleNameInput = document.getElementById('presaleName');
    const presaleDescriptionInput = document.getElementById('presaleDescription');
    
    // Загружаем список расчетов при загрузке страницы
    loadPresalesList();
    
    // Обработчики для модального окна
    addPresaleBtn.addEventListener('click', function() {
        addPresaleModal.style.display = 'block';
    });
    
    closeModal.addEventListener('click', function() {
        addPresaleModal.style.display = 'none';
    });
    
    cancelPresaleBtn.addEventListener('click', function() {
        addPresaleModal.style.display = 'none';
    });
    
    submitPresaleBtn.addEventListener('click', async function() {
        const name = presaleNameInput.value.trim();
        const description = presaleDescriptionInput.value.trim();
        
        if (!name) {
            alert('Пожалуйста, введите название расчета');
            return;
        }
        
        try {
            const response = await fetch('http://127.0.0.1:8000/presales/add/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    name: name,
                    description: description || null
                })
            });
            
            if (!response.ok) {
                throw new Error(`Ошибка HTTP: ${response.status}`);
            }
            
            const data = await response.json();
            console.log('Новый расчет добавлен:', data);
            
            // Закрываем модальное окно
            addPresaleModal.style.display = 'none';
            
            // Очищаем поля формы
            presaleNameInput.value = '';
            presaleDescriptionInput.value = '';
            
            // Обновляем список расчетов
            loadPresalesList();
            
        } catch (error) {
            console.error('Ошибка при добавлении расчета:', error);
            alert('Произошла ошибка при добавлении расчета');
        }
    });
    
    // Закрытие модального окна при клике вне его
    window.addEventListener('click', function(event) {
        if (event.target === addPresaleModal) {
            addPresaleModal.style.display = 'none';
        }
    });
    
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
    dropdown.addEventListener('change', async function() {
        const selectedId = this.value;
        
        if (!selectedId) {
            detailsContainer.style.display = 'none';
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
        calculationName.textContent = `${selectedId} - Загрузка...`;
        calculationDescription.textContent = '';
        casesTableBody.innerHTML = '<tr class="empty-row"><td colspan="3">Загрузка данных о шкафах...</td></tr>';
    }
    
    function displayCalculationDetails(data) {
        // Заполняем основную информацию
        calculationName.textContent = `${data.id} - ${data.name}`;
        calculationDescription.textContent = data.description || 'Описание отсутствует';
        
        // Заполняем таблицу шкафов
        casesTableBody.innerHTML = '';
        
        if (data.cases && data.cases.length > 0) {
            data.cases.forEach(caseItem => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${caseItem.id}</td>
                    <td>${caseItem.short_name}</td>
                    <td>${caseItem.full_name}</td>
                `;
                casesTableBody.appendChild(row);
            });
        } else {
            casesTableBody.innerHTML = '<tr class="empty-row"><td colspan="3">Нет данных о шкафах</td></tr>';
        }
    }
    
    function showDetailsError(error) {
        detailsContainer.style.display = 'block';
        calculationName.textContent = 'Ошибка загрузки';
        calculationDescription.textContent = '';
        casesTableBody.innerHTML = `<tr class="empty-row"><td colspan="3">Ошибка: ${error.message}</td></tr>`;
    }
});