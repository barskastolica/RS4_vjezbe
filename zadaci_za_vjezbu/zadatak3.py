"""
ISTEK VREMENA I OBRADA IZNIMKI:
Nadzorni centar na odgovor pojedine kamere čeka najviše 1 sekundu.
Za provjeru programa simulirajte sljedeće mrežne uvjete pomoću asyncio.sleep().

Kamera 	Ponašanje pri dohvatu
1 	    Nakon 0,2 s vraća brzinu od 48 km/h.
2 	    Nakon 2 s vraća brzinu od 65 km/h.
3 	    Nakon 0,1 s podiže iznimku ConnectionError.
4 	    Nakon 0,4 s vraća brzinu od 52 km/h.

    Pokrenite sva četiri dohvata konkurentno. Ograničite trajanje svakog pojedinog dohvata funkcijom asyncio.wait_for().

    Za svaku kameru obradite asyncio.TimeoutError i ConnectionError te zabilježite razlog neuspjeha.
    Na kraju ispišite po jedan redak za svaku kameru s izmjerenom brzinom ili razlogom neuspjeha.

    Izračunajte prosječnu brzinu samo iz uspješnih očitanja. Za podatke iz tablice trebali biste dobiti 50 km/h.
    Što će program ispisati ako sve četiri kamere zakasne?
"""
import asyncio

async def dohvati_brzinu(kamera_id):
    if kamera_id == 1:
        await asyncio.sleep(0.2)
        return 48
    elif kamera_id == 2:
        await asyncio.sleep(2)
        return 65
    elif kamera_id == 3:
        await asyncio.sleep(0.1)
        raise ConnectionError(f"Kamera {kamera_id} nije dostupna")
    elif kamera_id == 4:
        await asyncio.sleep(0.4)
        return 52

async def obradi_citanje(kamera_id):
    try:
        brzina = await asyncio.wait_for(dohvati_brzinu(kamera_id), timeout=1)
        return kamera_id, brzina, None
    except asyncio.TimeoutError:
        return kamera_id, None, "Isteklo vrijeme"
    except ConnectionError:
        return kamera_id, None, "Greska u povezivanju"

async def main():
    kamera_ids = [1, 2, 3, 4]
    tasks = [obradi_citanje(kamera_id) for kamera_id in kamera_ids]
    rezultati = await asyncio.gather(*tasks)
    uspjesna_ocitanja = []
    for kamera_id, brzina, greska in rezultati:
        if greska is None:
            print(f"Kamera {kamera_id}: {brzina} km/h")
            uspjesna_ocitanja.append(brzina)
        else:
            print(f"Kamera {kamera_id}: {greska}")

    if len(uspjesna_ocitanja)>0:
        prosjek = sum(uspjesna_ocitanja)/len(uspjesna_ocitanja)
        print(f"Prosjecna brzina: {prosjek:.2f} km/h")
    else:
        print("Nema uspjesnih ocitanja")

asyncio.run(main())



    