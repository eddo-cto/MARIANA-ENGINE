# PREREG rankI2 — conferma della porta senza la goccia sui valori (registrato prima dei dati)
Ipotesi nate in rankI (esplorative) ora sottoposte a conferma su un gold nuovo, con la regola congelata nel codice
(stillicidio_fonti.copia_verificata, SOGLIA_COPIA = 1, hash qui sotto):
H5: precisione di "copia verificata" sulle coppie proposte dal propagatore (P+S') >= 0,75 (media su 8 corse), IC95
bootstrap sugli insiemi con estremo inferiore >= 0,60.
H6: precisione di P+S' − precisione di P >= 0,15.
H7 (descrittiva): richiamo di P+S'; stabilità (kappa di Fleiss) di P e P+S'.
H8 (descrittiva): S' da sola (somma senza g1 >= 2 tra tutte le coppie): precisione e richiamo.
Gold: 12 insiemi nuovi, generatore Sonnet separato con istruzioni diverse da rankI: almeno un insieme su due con 3 o più
origini INDIPENDENTI che danno lo stesso valore (il caso che ha ingannato g1), temi diversi da rankI. Controllore separato.
Valutazione: stesso script di rankI con le misure P+S' aggiunte (valuta_rankI2.py, hash qui sotto). Un solo giro, nessuna
ritaratura. Rischio dichiarato: stesso fornitore per generatore e propagatore; gold sintetico.
