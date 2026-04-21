

// Получаем элементы
const nameInput = document.getElementById('nameInput');
const submitBtn = document.getElementById('submitBtn');
const messageDiv = document.getElementById('message');

// Функция отправки имени
function submitName() {
    const name = nameInput.value.trim();

    // Очищаем предыдущее сообщение
    messageDiv.className = 'message';
    messageDiv.textContent = '';

    // Проверка: имя не должно быть пустым
    if (name === '') {
        messageDiv.className = 'message error';
        messageDiv.textContent = '❌ Пожалуйста, введите ваше имя!';
        nameInput.style.border = '2px solid #C62828';
        setTimeout(() => {
            nameInput.style.border = 'none';
        }, 2000);
        return;
    }

    // Проверка: имя должно содержать только буквы и пробелы
    const nameRegex = /^[A-Za-zА-Яа-яЁё\s]{2,50}$/;
    if (!nameRegex.test(name)) {
        messageDiv.className = 'message error';
        messageDiv.textContent = '❌ Имя должно содержать только буквы (от 2 до 50 символов)!';
        nameInput.style.border = '2px solid #C62828';
        setTimeout(() => {
            nameInput.style.border = 'none';
        }, 2000);
        return;
    }

    // Успешная отправка
    messageDiv.className = 'message success';
    messageDiv.textContent = `Добро пожаловать, ${name}!`;

    // Очищаем поле ввода (опционально)
    // nameInput.value = '';

    // Здесь можно добавить отправку данных на сервер
    console.log(`Отправлено имя: ${name}`);

    // Пример отправки на сервер (раскомментируйте если нужно)

    fetch('/register_user', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ name: name })
    })
        .then(response => response.json())
        .then(data => {
            console.log('Успех:', data);
            window.location.href = '/chats';
        })
        .catch(error => {
            console.error('Ошибка:', error);
        });
}

// Обработчик нажатия на кнопку
submitBtn.addEventListener('click', submitName);

// Обработчик нажатия клавиши Enter в поле ввода
nameInput.addEventListener('keypress', function (event) {
    if (event.key === 'Enter') {
        event.preventDefault();
        submitName();
    }
});

// Очистка сообщения при вводе текста
nameInput.addEventListener('input', function () {
    messageDiv.className = 'message';
    messageDiv.textContent = '';
});
const themeToggle = document.getElementById('themeToggle');
const themeStorageKey = 'college-chat-theme';
const savedTheme = localStorage.getItem(themeStorageKey);
const preferredTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';

function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem(themeStorageKey, theme);
    themeToggle.textContent = theme === 'dark' ? 'Light' : 'Dark';
}

applyTheme(savedTheme || preferredTheme);

themeToggle.addEventListener('click', () => {
    const currentTheme = document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light';
    applyTheme(currentTheme === 'dark' ? 'light' : 'dark');
});