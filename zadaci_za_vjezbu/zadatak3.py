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
