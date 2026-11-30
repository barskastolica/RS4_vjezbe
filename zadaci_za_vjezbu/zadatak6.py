"""
POUZDAN DOHVAT CINJENICA O MACKAMA:
Nadogradite program iz zadatka 5.2. tako da pokuša prikupiti po jednu činjenicu za svaki od osam numeriranih zahtjeva,
čak i kada neki od njih zakasne ili servis vrati pogrešku.

    Koristite jednu HTTP-sesiju i zajednički semafor koji dopušta najviše tri aktivna dohvata.
    Svaki pokušaj, uključujući ponovljene, mora dobiti mjesto. Od tog trenutka smije trajati najviše 2 sekunde.

    Ponovite dohvat ako istekne vrijeme ili poslužitelj vrati 503 Service Unavailable.
    Dopustite najviše tri pokušaja po zahtjevu, uz odgode od 0,5 s i 1 s.
    Oslobodite mjesto na semaforu prije čekanja kako bi za to vrijeme drugi zahtjev mogao krenuti.
    Za ostale neuspješne HTTP statuse odmah zabilježite neuspjeh tog zahtjeva.

    Za svaki zahtjev ispišite njegov broj, broj pokušaja i činjenicu ili razlog neuspjeha.
    Na kraju ispišite koliko je činjenica dohvaćeno, koliko je zahtjeva završilo neuspjehom
    i koliko je ukupno pokušaja bilo potrebno.

Provjera. Prije slanja stvarnih zahtjeva zamijenite samo dohvat simulacijom. Neka zahtjev 2 zakasni u prvom pokušaju,
zahtjev 5 svaki put vrati status 503, a svi ostali pokušaji uspiju.
Očekivani rezultat je 7 dohvaćenih činjenica, 1 neuspješan zahtjev i 11 pokušaja ukupno.
Zatim pokrenite isti program sa stvarnim API-jem.
"""
#NAPOMENA: zadatak napravljen uz AI
import asyncio
import aiohttp

SIMULACIJA = False


async def dohvati_cinjenicu(klijent, broj_zahtjeva, pokusaj):
    if SIMULACIJA:
        if broj_zahtjeva == 2 and pokusaj == 1:
            await asyncio.sleep(3)
            return 200, {}

        elif broj_zahtjeva == 5:
            return 503, None

        else:
            await asyncio.sleep(0.2)
            return 200, {
                'fact': f"Primjer cinjenice o macki broj {broj_zahtjeva}",
                'length': 45
            }

    else:
        async with klijent.get("https://catfact.ninja/fact") as response:
            if response.status == 503:
                return 503, None

            response.raise_for_status()
            podaci = await response.json()
            return response.status, podaci


async def dohvati_ponavljanje(klijent, broj_zahtjeva, semafor):
    max_pokusaja = 3
    odgoda = 0.5

    for pokusaj in range(1, max_pokusaja + 1):
        try:
            async with semafor:
                print(f"Zahtjev {broj_zahtjeva}: Pokusaj {pokusaj}/{max_pokusaja}")

                status, podaci = await asyncio.wait_for(
                    dohvati_cinjenicu(klijent, broj_zahtjeva, pokusaj),
                    timeout=2
                )

                if status == 503:
                    print(f"Zahtjev {broj_zahtjeva}: Status 503")
                else:
                    print(f"Zahtjev {broj_zahtjeva}: Uspjeh")
                    return broj_zahtjeva, podaci, pokusaj

        except asyncio.TimeoutError:
            print(f"Zahtjev {broj_zahtjeva}: Isteklo vrijeme")

        except aiohttp.ClientResponseError as e:
            print(f"Zahtjev {broj_zahtjeva}: HTTP greska {e.status}")
            return broj_zahtjeva, None, pokusaj

        except Exception as e:
            print(f"Zahtjev {broj_zahtjeva}: Greska - {e}")
            return broj_zahtjeva, None, pokusaj

        if pokusaj == max_pokusaja:
            print(f"Zahtjev {broj_zahtjeva}: Odustajemo")
            return broj_zahtjeva, None, pokusaj

        print(f"Cekamo {odgoda} sec prije ponavljanja")
        await asyncio.sleep(odgoda)
        odgoda *= 2

    return broj_zahtjeva, None, max_pokusaja


async def main():
    async with aiohttp.ClientSession() as session:
        semafor = asyncio.Semaphore(3)

        rezultati = await asyncio.gather(
            *[dohvati_ponavljanje(session, i, semafor) for i in range(1, 9)]
        )

    uspjesni = 0
    neuspjesni = 0
    ukupno_pokusaja = 0

    print("Rezultati")

    for broj, podaci, pokusaji in rezultati:
        ukupno_pokusaja += pokusaji

        if podaci is not None:
            uspjesni += 1
            print(f"Zahtjev {broj}: {pokusaji} pokusaja - {podaci['fact']}")
        else:
            neuspjesni += 1
            print(f"Zahtjev {broj}: {pokusaji} pokusaja - Neuspjesan dohvat")

    print("\n--- Statistika ---")
    print("Dohvacene cinjenice:", uspjesni)
    print("Neuspjesni zahtjevi:", neuspjesni)
    print("Ukupno pokusaja:", ukupno_pokusaja)


asyncio.run(main())