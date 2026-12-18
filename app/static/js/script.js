const form = document.getElementById('upload-form');
const fileInput = document.getElementById('images');
const fileList = document.getElementById('file-list');
const statusBlock = document.getElementById('status');
const submitButton = document.getElementById('submit-button');
let previewUrls = [];
const emailInput = document.getElementById('email');
const subscribeButton = document.getElementById('subscribe-button');
const unsubscribeButton = document.getElementById('unsubscribe-button');
const newsletterStatus = document.getElementById('newsletter-status');

fileInput.addEventListener('change', () => {
    previewUrls.forEach(url => URL.revokeObjectURL(url));
    previewUrls = [];

    fileList.innerHTML = '';

    const files = Array.from(fileInput.files);

    if (files.length === 0) {
        return;
    }

    const title = document.createElement('p');
    title.textContent = `Выбрано изображений: ${files.length}`;
    fileList.appendChild(title);

    const previewContainer = document.createElement('div');
    previewContainer.className = 'preview-container';

    files.forEach(file => {
        if (!file.type.startsWith('image/')) {
            return;
        }

        const url = URL.createObjectURL(file);
        previewUrls.push(url);

        const previewItem = document.createElement('div');
        previewItem.className = 'preview-item';

        const image = document.createElement('img');
        image.src = url;
        image.alt = file.name;

        const name = document.createElement('p');
        name.textContent = file.name;

        previewItem.appendChild(image);
        previewItem.appendChild(name);

        previewContainer.appendChild(previewItem);
    });

    fileList.appendChild(previewContainer);
});

form.addEventListener('submit', async (event) => {
    event.preventDefault();

    const files = fileInput.files;

    if (files.length === 0) {
        statusBlock.textContent = 'Выберите изображения.';
        return;
    }

    const formData = new FormData();

    Array.from(files).forEach(file => {
        formData.append('images', file);
    });

    formData.append('email', document.getElementById('email').value);

    submitButton.disabled = true;
    statusBlock.textContent = 'Отправка изображений...';

    try {
        const response = await fetch('/blur', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Ошибка отправки изображений.');
        }

        statusBlock.textContent = 'Изображения отправлены в обработку.';

        await checkProcessingStatus(data.group_id);

    } catch (error) {
        statusBlock.textContent = error.message;
    } finally {
        submitButton.disabled = false;
    }
});

async function checkProcessingStatus(groupId) {
    const checkInterval = 2000;

    while (true) {
        await new Promise(resolve => setTimeout(resolve, checkInterval));

        try {
            const response = await fetch(`/status/${groupId}`);
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Ошибка получения статуса.');
            }

            statusBlock.textContent =
                `Обработано: ${data.completed} из ${data.total}. ` +
                `Ошибок: ${data.failed}. ` +
                `Прогресс: ${data.progress}%`;

            if (data.finished) {
                statusBlock.textContent =
                    `Обработка завершена! ` +
                    `Успешно: ${data.completed}. ` +
                    `Ошибок: ${data.failed}.`;
                break;
            }

        } catch (error) {
            statusBlock.textContent = error.message;
            break;
        }
    }
}

subscribeButton.addEventListener('click', () => {
    manageSubscription('/subscribe', 'Подписка оформлена!');
});

unsubscribeButton.addEventListener('click', () => {
    manageSubscription('/unsubscribe', 'Вы отписались от рассылки.');
});


async function manageSubscription(url, successMessage) {
    if (!emailInput.value || !emailInput.checkValidity()) {
        emailInput.reportValidity();
        return;
    }

    subscribeButton.disabled = true;
    unsubscribeButton.disabled = true;
    newsletterStatus.textContent = 'Отправка запроса...';

    try {
        const response = await fetch(url, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            body: new URLSearchParams({
                email: emailInput.value
            })
        });

        if (!response.ok) {
            const data = await response.json();
            throw new Error(data.error || 'Не удалось выполнить запрос.');
        }

        newsletterStatus.textContent = successMessage;

    } catch (error) {
        newsletterStatus.textContent = error.message;
    } finally {
        subscribeButton.disabled = false;
        unsubscribeButton.disabled = false;
    }
}