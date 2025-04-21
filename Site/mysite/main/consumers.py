import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):  # 🔹 1. 클라이언트가 WebSocket 연결 요청 시
        self.ticket_id = self.scope['url_route']['kwargs']['ticket_id']
        self.room_group_name = f'ticket_{self.ticket_id}'

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()  # 연결 수락 필수

    async def disconnect(self, close_code):  # 🔹 2. 연결 종료 시
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):  # 🔹 3. 클라이언트로부터 메시지를 수신
        data = json.loads(text_data)
        message = data['message']
        username = self.scope["user"].username

        # 메시지를 같은 그룹 사용자에게 브로드캐스트
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username,
            }
        )

    async def chat_message(self, event):  # 🔹 4. 그룹 메시지를 클라이언트로 전송
        await self.send(text_data=json.dumps({
            'message': event['message'],
            'username': event['username']
        }))
