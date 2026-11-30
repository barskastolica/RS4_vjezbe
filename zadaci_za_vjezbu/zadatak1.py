"""
SIMULACIJA SLANJA I OBRADE ZAHTJEVA:
Tri prometne kamere obrađuju zahtjeve različitim brzinama.
Prvoj za obradu trebaju 3 sekunde, drugoj 1 sekunda, a trećoj 2 sekunde.

    Napišite korutinu posalji_zahtjev(kamera_id, trajanje). 
    Pri slanju ispišite oznaku kamere, simulirajte čekanje odgovora pozivom await asyncio.sleep(trajanje),
    a pri primitku odgovora ponovno ispišite oznaku i vratite je kao rezultat.

    U korutini main() pošaljite zahtjeve kamerama redom 1, 2 i 3.
    Prvi ih put pošaljite sekvencijalno, a drugi put konkurentno pomoću asyncio.gather().
    Svako izvođenje zasebno izmjerite funkcijom time.perf_counter().

    Prije pokretanja predvidite trajanje obaju izvođenja.
    U konkurentnoj inačici usporedite redoslijed primitka odgovora s redoslijedom oznaka u
    listi koju vraća gather(). Kako objašnjavate razliku?
"""
