import asyncio

async def fetch_camera_speed(attempt):
    response_time = 0.5 if attempt <= 2 else 0.05
    await asyncio.sleep(response_time)
    return 48.2

"""
#retry implementacija
async def main():
    max_attempts = 4
    for attempt in range(1, max_attempts+1):
        print(f"Pokusaj {attempt}/{max_attempts}")
        try:
            speed = await asyncio.wait_for(fetch_camera_speed(attempt), timeout=0.2)
        except asyncio.TimeoutError:
            if attempt == max_attempts:
                print("Kamera nije odgovorila na vrijeme, odustajemo!")
                return
            print("Istek vremena. Odmah pokusavamo ponovno!")
        else:
            print(f"Prosjecna brzina: {speed} km/h")
            return

asyncio.run(main())
"""

#backoff implementacija
async def main():
    max_attempts = 4
    delay = 1

    for attempt in range(1, max_attempts+1):
        print(f"Pokusaj {attempt}/{max_attempts}")
        try:
            speed = await asyncio.wait_for(fetch_camera_speed(attempt), timeout=0.2)
        except asyncio.TimeoutError:
            if attempt == max_attempts:
                print("Kamera nije odgovorila na vrijeme, odustajemo!")
                return
            print(f"Istek vremena. Sljedeci pokusaj za {delay} sec.")
            await asyncio.sleep(delay)
            delay *= 2
        else:
            print(f"Prosjecna brzina: {speed} km/h")
            return

asyncio.run(main())