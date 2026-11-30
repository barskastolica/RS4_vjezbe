"""
OGRANICAVANJE BROJA AKTIVNIH ZAHTJEVA:
Poslužitelj istodobno može obrađivati tri zahtjeva. Napišite program koji mu šalje osam zahtjeva.
Obradu svakog zahtjeva simulirajte čekanjem od 1 sekunde.

    U korutini main() stvorite jedan asyncio.Semaphore(3) i proslijedite ga svim korutinama.
    Svih osam pokrenite pomoću asyncio.gather().

    Pratite koliko je zahtjeva trenutačno u obradi. Uvećajte brojač kad zahtjev dobije mjesto,
    smanjite ga po završetku obrade i zabilježite najveću dosegnutu vrijednost.

    Pokrenite program s ograničenjem od 3, a zatim od 4 zahtjeva. Za oba izvođenja ispišite najveći
    zabilježeni broj aktivnih zahtjeva i ukupno trajanje. Kako biste iz broja zahtjeva, trajanja jedne obrade
    i ograničenja konkurentnosti procijenili ukupno trajanje svakog izvođenja?
"""
import asyncio
import time

aktivni = 0
najveca_vrijednost = 0

async def obradi_zahtjev(broj_zahtjeva, semafor):
    global aktivni, najveca_vrijednost
    async with semafor:
        aktivni += 1

        if aktivni > najveca_vrijednost:
            najveca_vrijednost = aktivni

        print(f"Zahtjev {broj_zahtjeva}: obrada zapocela")
        print("Aktivni zahtjevi:", aktivni) 
        await asyncio.sleep(1)
        print(f"Zahtjev {broj_zahtjeva}: obrada zavrsena")
        aktivni -= 1

async def main():
    global aktivni, najveca_vrijednost
    print("Ogranicenje: 3")
    aktivni = 0
    najveca_vrijednost = 0
    semafor = asyncio.Semaphore(3)
    start = time.perf_counter()
    tasks = [obradi_zahtjev(broj_zahtjeva, semafor) for broj_zahtjeva in range(1, 9)]
    await asyncio.gather(*tasks)
    end = time.perf_counter() - start
    print("Najveci broj aktivnih zahtjeva:", najveca_vrijednost)
    print(f"Ukupno vrijeme izvodenja: {end:.2f} sec")

    print("Ogranicenje: 4")
    aktivni = 0
    najveca_vrijednost = 0
    semafor = asyncio.Semaphore(4)
    start = time.perf_counter()
    tasks = [obradi_zahtjev(broj_zahtjeva, semafor) for broj_zahtjeva in range(1, 9)]
    await asyncio.gather(*tasks)
    end = time.perf_counter() - start
    print("Najveci broj aktivnih zahtjeva:", najveca_vrijednost)
    print(f"Ukupno vrijeme izvodenja: {end:.2f} sec")

asyncio.run(main())
