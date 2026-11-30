"""
SIMULACIJA SLANJA I OBRADE ZAHTJEVA:
Tri prometne kamere obrađuju zahtjeve različitim brzinama.
Prvoj za obradu trebaju 3 sekunde, drugoj 1 sekunda, a trećoj 2 sekunde.

    Napišite korutinu posalji_zahtjev(kamera_id, trajanje). 
    Pri slanju ispišite oznaku kamere, simulirajte čekanje odgovora pozivom await asyncio.sleep(trajanje),
    a pri primitku odgovora ponovno ispišite oznaku i vratite je kao rezultat.

    U korutini main() pošaljite zahtjeve kamerama redom 1, 2 i 3.
    Prvi ih put pošaljite sekvencijalno, a drugi put konkurentno pomoću asyncio.gather().
    Svako izvođenje zasebno izmjerite funkcijom time.perf_counter().

    Prije pokretanja predvidite trajanje obaju izvođenja.
    U konkurentnoj inačici usporedite redoslijed primitka odgovora s redoslijedom oznaka u
    listi koju vraća gather(). Kako objašnjavate razliku?
"""
import asyncio
import time

async def posalji_zahtjev(kamera_id, trajanje):
    print(f"Kamera {kamera_id}: zahtjev poslan")
    await asyncio.sleep(trajanje)
    print(f"Kamera {kamera_id}: zahtjev primljen")
    return kamera_id

async def main():
    trajanja = {1: 3, 2: 1, 3: 2}
    print("Sekvencijalno")
    start = time.perf_counter()
    for kamera_id, trajanje in trajanja.items():
        await posalji_zahtjev(kamera_id, trajanje)
    end = time.perf_counter() - start
    print(f"Sekvencijalno trajanje: {end:.2f} sec")

    print("Konkurentno")
    start = time.perf_counter()
    tasks = [posalji_zahtjev(kamera_id, trajanje) for kamera_id, trajanje in trajanja.items()]
    rezultat = await asyncio.gather(*tasks)
    end = time.perf_counter() - start
    print(f"Konkurentno trajanje: {end:.2f} sec")
    print(f"Redoslijed: {rezultat}")

asyncio.run(main())

#Sekvencijalno traje minimalno 6 sekundi jer se zbrajaju trajanja svakog zahtjeva
#Konkurentno traje 3 sekunde zato sta je to najduze trajanje jednog zahtjeva
#asyncio.gather() vraca rezultate onim redoslijedom kojim su zahtjevi poslani, a odgovori dolaze kako koji zahtjev prije zavrsi