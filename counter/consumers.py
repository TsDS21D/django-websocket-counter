import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import ButtonClick

class CounterConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add(
            "counter",
            self.channel_name
        )
        await self.accept()
        
        # Send current count on connection
        count = await self.get_current_count()
        await self.send(text_data=json.dumps({
            'type': 'current_count',
            'count': count
        }))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            "counter",
            self.channel_name
        )

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message_type = text_data_json['type']

        if message_type == 'button_click':
            # Increment count
            new_count = await self.increment_count()
            
            # Send to all connected clients
            await self.channel_layer.group_send(
                "counter",
                {
                    'type': 'count_update',
                    'count': new_count
                }
            )

    async def count_update(self, event):
        count = event['count']
        await self.send(text_data=json.dumps({
            'type': 'count_update',
            'count': count
        }))

    @database_sync_to_async
    def get_current_count(self):
        click_obj, created = ButtonClick.objects.get_or_create(id=1)
        return click_obj.count

    @database_sync_to_async
    def increment_count(self):
        click_obj, created = ButtonClick.objects.get_or_create(id=1)
        click_obj.count += 1
        click_obj.save()
        return click_obj.count