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
