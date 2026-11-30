import asyncio
import random

async def fetch_camera_data(camera_id, semaphore):
    max_attempts = 3
    delay = 1

    for attempt in range(1, max_attempts+1):
        async with semaphore:
            print(f"Kamera {camera_id}: Pokusaj {attempt}/{max_attempts}")
            try:
                response_time = 0.5 if camera_id != 10 else 3
                await asyncio.wait_for(asyncio.sleep(response_time), timeout=0.2)
                print(f"Kamera {camera_id}: Podaci dohvaceni.")
                return f"Podaci s kamere {camera_id}"
            except asyncio.TimeoutError:
                if attempt == max_attempts:
                    print(f"Kamera {camera_id}: Nije odgovorila na vrijeme. Odustajemo!")
                    return None
                print(f"Kamera {camera_id}: istek vremena. Sljedeci pokusaj za {delay} sec.")
                await asyncio.sleep(delay)
                delay *= 2

async def main():
    semaphore = asyncio.Semaphore(3)
    camera_ids = range(1, 11)
    tasks = [fetch_camera_data(camera_id, semaphore) for camera_id in camera_ids]
    results = await asyncio.gather(*tasks)
    print("Rezultati:",results)

asyncio.run(main())