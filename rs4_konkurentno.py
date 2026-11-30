import asyncio
import time
import aiohttp

"""
with open("ima_je.txt", "r") as file:
    sadrzaj = file.read()
    print(sadrzaj)
"""
"""
try:
    with open("nema_je.txt", "r") as file:
        sadrzaj = file.read
except Exception as e:
    print(f"Greska: {e}")
"""

"""
#Primjer 4: Pet konkurentnih zahtjeva u zajednickoj HTTP sesiji
async def get_cat_fact(session):
    response = await session.get("http://catfact.ninja/fact")
    fact_dict = await response.json()
    print(fact_dict["fact"])

async def main():
    async with aiohttp.ClientSession() as session:
        cat_fact_korutine = [get_cat_fact(session) for i in range(5)]
        await asyncio.gather(*cat_fact_korutine)

asyncio.run(main())
"""

"""
#Primjer 5: Usporedba sekvencjalnog i konkurentnog slanja 15 zahtjeva
async def get_cat_fact(session):
    print("Šaljemo zahtjev za mačji fact!")
    response = await session.get("http://catfact.ninja/fact")
    fact = await response.json()
    print(fact['fact'])

async def main():
    t1 = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        cat_fact_korutine = [get_cat_fact(session) for i in range(15)]
        await asyncio.gather(*cat_fact_korutine)
    t2 = time.perf_counter()
    print(f"Izvršavanje programa traje: {t2-t1:.2f} sec")

asyncio.run(main())
"""
"""
#Primjer 6: Raspoređivanje zadataka i prikupljanje rezultata
async def get_cat_fact(session):
    print("Šaljemo zahtjev za mačji fact!")
    response = await session.get("https://catfact.ninja/fact")
    fact = await response.json()
    print(fact['fact'])

async def main():
    t1 = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        cat_fact_tasks = [asyncio.create_task(get_cat_fact(session)) for i in range(15)]
        for task in cat_fact_tasks:
            await task
    t2 = time.perf_counter()
    print(f"Vrijeme izvođenja: {t2-t1:.2f} sec")

asyncio.run(main())

"""

"""
#Primjer 7: Redoslijed pritizanja odgovora
async def get_cat_fact(session, broj):
    response = await session.get("https://catfact.ninja/fact")
    data = await response.json()
    print(f"{broj}: {data['fact']}")
    return data['fact']

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [asyncio.create_task(get_cat_fact(session, broj)) for broj in range(1, 6)]
        facts = await asyncio.gather(*tasks)

    print(f"Redoslijed rezultata u listi: ")
    for broj, fact in enumerate(facts, start=1):
        print(f"{broj}: {fact}")

asyncio.run(main())
"""
"""
#Primjer 8: Simulacija pogreške i kašnjenja prometne kamere
async def fetch_camera_data(camera_id):
    print(f"Fetching data from camera {camera_id}")
    await asyncio.sleep(camera_id * 2)
    if camera_id == 3:
        raise Exception("Camera 3 is unreachable!")
    print(f"Data from camera {camera_id} is fetched!")
    return f"Data from camera {camera_id}"

async def main():
    camera_ids = [1, 2, 3, 4, 5]
    tasks = [fetch_camera_data(camera_id) for camera_id in camera_ids]

    try:
        results = await asyncio.gather(*tasks)
        print("All camera data fetched:", results)
    except Exception as e:
        print("An error occured while fetching camera data:", e)

asyncio.run(main())
"""

"""
#Primjer 9: Vremensko ograničenje za skup kamera i za pojedinu kameru
#za skup:
async def fetch_camera_data(camera_id):
    print(f"Fetching data from camera: {camera_id}")
    await asyncio.sleep(camera_id*2 if camera_id !=3 else 20)
    print(f"Data from camera {camera_id} fetched")
    return f"Data from camera {camera_id}"

async def main():
    camera_ids = [1, 2, 3, 4, 5]
    tasks = [fetch_camera_data(camera_id) for camera_id in camera_ids]

    try:
        results = await asyncio.wait_for(asyncio.gather(*tasks), timeout=10)
        print("All camera data fetched!", results)
    except asyncio.TimeoutError:
        print("A timeout occured while fetching camera data")
    except Exception as e:
        print("An error occured while fetching camera data", e)

asyncio.run(main())
"""
"""
#za pojedinu kameru:
async def fetch_camera_data(camera_id):
    print(f"Fetching data from camera {camera_id}...")
    try:
        await asyncio.wait_for(asyncio.sleep(camera_id*2 if camera_id!=3 else 20), timeout=10)
        print(f"Data from camera {camera_id} fetched!")
        return f"Data from camera {camera_id}"
    except asyncio.TimeoutError:
        print(f"Timeout while fetching data from camera {camera_id}")
        return None

async def main():
    camera_ids = [1, 2, 3, 4, 5]
    tasks = [fetch_camera_data(camera_id) for camera_id in camera_ids]
    results = await asyncio.gather(*tasks)
    print("All camera data fetched", results)

asyncio.run(main())
"""
#Primjer 10: Vremensko ogranicenje pri dohvatu API-ja
async def get_cat_fact(session):
    async with session.get("https://catfact.ninja/fact") as response:
        data = await response.json()
        return data['fact']

async def main():
    async with aiohttp.ClientSession() as session:
        try:
            return await asyncio.wait_for(get_cat_fact(session), timeout=10)
        except asyncio.TimeoutError:
            print("Isteklo je vrijeme za dohvat cinjenice!")
            return None
        
print(asyncio.run(main()))