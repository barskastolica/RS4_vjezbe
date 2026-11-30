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