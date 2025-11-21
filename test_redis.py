import os
import django
import asyncio
from channels.layers import get_channel_layer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'counter_project.settings')
django.setup()

async def test_redis():
    channel_layer = get_channel_layer()
    
    # Test sending a message
    await channel_layer.send('test_channel', {
        'type': 'test.message',
        'text': 'Hello Redis!'
    })
    
    # Test receiving a message
    message = await channel_layer.receive('test_channel')
    print("Received:", message)

# Run the test
asyncio.run(test_redis())