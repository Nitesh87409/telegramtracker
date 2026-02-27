import os
import asyncio
from telethon import TelegramClient
from telethon.tl.types import UserStatusOnline

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
target_phone = os.getenv("TARGET_PHONE")

client = TelegramClient("session", api_id, api_hash)
last_online = None

async def main():
    global last_online
    
    user = await client.get_entity(target_phone)
    print("Monitoring started...")

    while True:
        try:
            user = await client.get_entity(user.id)
            online = isinstance(user.status, UserStatusOnline)

            if online and last_online is not True:
                await client.send_message("me", "🟢 ONLINE")
                last_online = True

            if not online and last_online is not False:
                await client.send_message("me", "🔴 OFFLINE")
                last_online = False

        except Exception as e:
            print("Error:", e)

        await asyncio.sleep(20)

with client:
    client.loop.run_until_complete(main())