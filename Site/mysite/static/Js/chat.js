document.addEventListener('DOMContentLoaded', () => {
    const ticketIdElement = document.getElementById('ticket-id');

    if (!ticketIdElement) {
        console.error('ticket-id script element not found.');
        return;
    }

    let ticketId;
    try {
        ticketId = JSON.parse(ticketIdElement.textContent);
        console.log('ticketId:', ticketId);
    } catch (e) {
        console.error('Failed to parse ticketId:', e);
        return;
    }

    const protocol = window.location.protocol === 'https:' ? 'wss' : 'ws';
    const chatSocket = new WebSocket(`${protocol}://${window.location.host}/ws/ticket/${ticketId}/`);

    chatSocket.onmessage = function (e) {
        const data = JSON.parse(e.data);
        const messageElement = document.createElement('div');
        messageElement.innerHTML = `<strong>${data.sender}</strong>: ${data.message}`;
        document.getElementById('chat-box').appendChild(messageElement);
        // 스크롤 항상 아래로
        document.getElementById('chat-box').scrollTop = document.getElementById('chat-box').scrollHeight;
    };

    chatSocket.onclose = function () {
        console.error('Chat socket closed unexpectedly');
    };

    const form = document.getElementById('chat-form');
    const messageInput = document.getElementById('message-input');

    if (form && messageInput) {
        form.addEventListener('submit', function (e) {
            e.preventDefault();
            const message = messageInput.value;
            if (message.trim()) {
                chatSocket.send(JSON.stringify({ message }));
                messageInput.value = '';
            }
        });
    } else {
        console.error('chat-form or message-input not found');
    }
});
