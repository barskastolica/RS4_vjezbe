import asyncio
import time
import random

async def process_camera(camera_id):
    print(f"Kamera {camera_id}: zapocinje obradu.")
    await asyncio.sleep(1)
    speeds = [random.randint(30, 130) for i in range(100)]
    average_speed = sum(speeds)/len(speeds)
    print(f"Kamera {camera_id}: projecna brzina {average_speed:.1f} km/h")
    return average_speed

async def main():
    start = time.perf_counter()
    tasks = [process_camera(j) for j in range(1, 101)]
    results = await asyncio.gather(*tasks)
    elapsed = time.perf_counter() - start
    print(f"Obradeno kamera: {len(results)}")
    print(f"Prosjecna brzina na temelju svih kamera: {sum(results)/len(results):.1f} km/h")
    print(f"Ukupno vrijeme: {elapsed:.1f} sec")

asyncio.run(main())
