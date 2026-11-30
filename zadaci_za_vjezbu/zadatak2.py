"""
KONKURENTNI DOHVAT CINJENICA O MACKAMA:
Napišite program koji s adrese https://catfact.ninja/fact dohvaća pet nasumičnih činjenica o mačkama i izdvaja najdulju.

    U korutini main() otvorite jednu sesiju (aiohttp.ClientSession ili httpx.AsyncClient) za svih pet zahtjeva.

    Napišite korutinu dohvati_cinjenicu(klijent, broj_zahtjeva) koja šalje jedan GET-zahtjev,
    provjerava status odgovora i iz JSON-a čita polja fact i length.
    Po primitku ispišite broj zahtjeva, a kao rezultat vratite broj zahtjeva, tekst i duljinu činjenice.

    Pokrenite svih pet dohvata konkurentno. Nakon što prikupite rezultate, ispišite tekst najdulje činjenice,
    njezinu duljinu i broj zahtjeva kojim je dohvaćena. Ako više činjenica ima istu najveću duljinu,
    dovoljno je ispisati jednu.
"""
import asyncio
import aiohttp

async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get("https://catfact.ninja/fact") as response:
        data = await response.json()
        print(f"Zahtjev {broj_zahtjeva}: odgovor primljen")
        return broj_zahtjeva, data['fact'], data['length']

async def main():
    async with aiohttp.ClientSession() as klijent:
        tasks = [dohvati_cinjenicu(klijent, broj_zahtjeva) for broj_zahtjeva in range(1, 6)]
        rezultati = await asyncio.gather(*tasks)

    najdulja = rezultati[0]
    for rezultat in rezultati:
        if rezultat[2]>najdulja[2]:
            najdulja = rezultat

    broj_zahtjeva, fact, length = najdulja
    print(f"Najdulja cinjenica: {fact}")
    print(f"Duljina: {length}")
    print(f"Broj zahtjeva: {broj_zahtjeva}")

asyncio.run(main())

