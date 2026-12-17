const button = document.getElementById('check-js');
const result = document.getElementById('result');

button.addEventListener('click', () => {
    result.textContent = 'JavaScript работает! Этот текст добавил static/js/script.js.';
});
