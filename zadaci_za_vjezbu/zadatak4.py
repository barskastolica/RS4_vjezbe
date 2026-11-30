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