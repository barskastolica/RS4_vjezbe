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