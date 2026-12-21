const button = document.getElementById('check-js');
const result = document.getElementById('result');

if (button && result) {
    button.addEventListener('click', () => {
        result.textContent = 'JavaScript работает! Этот текст добавил js/script.js.';
    });
}
