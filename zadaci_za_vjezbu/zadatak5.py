"""
PONOVNI POKUSAJI NAKON ISTEKA VREMENA:
Kamera u prvom pokušaju odgovara nakon 0,8 s, u drugom nakon 0,6 s, a u trećem nakon 0,1 s.
Klijent je pri svakom pokušaju spreman čekati najviše 0,3 s.

    Napišite korutinu koja prima redni broj pokušaja i simulira odgovarajuće trajanje dohvata.
    Kad dohvat uspije, neka vrati brzinu od 54 km/h.

    Na strani klijenta dopustite najviše tri pokušaja ukupno.
    Ako vrijeme istekne, pričekajte 0,5 s prije drugog pokušaja, a zatim udvostručite odgodu prije svakog sljedećeg pokušaja.
    Ispišite redni broj svakog pokušaja i njegov ishod.

    Isprobajte dva slučaja. Najprije provjerite da treći pokušaj vraća brzinu.
    Zatim postavite trajanje trećeg dohvata na 0,8 s. Provjerite da klijent nakon trećeg isteka odmah javlja neuspjeh.
    Koliko je zahtjeva poslao, a koliko je puta čekao između pokušaja?
"""
import asyncio

trajanja = [0.8, 0.6, 0.1]
#trajanja = [0.8, 0.6, 0.8]

async def dohvati_brzinu(pokusaj):
    await asyncio.sleep(trajanja[pokusaj - 1])
    return 54 

async def dohvati_ponavljanje():
    max_pokusaja = 3
    odgoda = 0.5

    for pokusaj in range(1, max_pokusaja + 1):
        print(f"Pokusaj {pokusaj}/{max_pokusaja}")

        try:
            brzina = await asyncio.wait_for(dohvati_brzinu(pokusaj), timeout=0.3)
            print("Dohvacanje uspjesno")
            print(f"Brzina: {brzina} km/h")
            return
        except asyncio.TimeoutError:
            print("Isteklo vrijeme")
            if pokusaj == max_pokusaja:
                print("Nema vise pokusaja, odustajemo")
                return

            print(f"Sljedeci pokusaj za {odgoda} sec")
            await asyncio.sleep(odgoda)
            odgoda *= 2

async def main():
    await dohvati_ponavljanje()

asyncio.run(main())

#Poslano je tri zahtjeva u oba slucaja, s dva cekanja izmedu
#u prvom slucaju (trajanja = [0.8, 0.6, 0.1]) treci pokusaj je vratio 54 km/h
#u drugom slucaju (trajanja = [0.8, 0.6, 0.8] svi pokusaji su neuspjesni)