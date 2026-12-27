# Esiti — lotto 2E-d (27 dicembre 2026). Pre-registrazione: PREREG_lotto2Ed.md.
C1 accuse su affermazioni coerenti di golddoc2 (150, replay deterministico): 0 accettate (prima 101).
C2 difetti veri ricalcolabili di golddoc2: 18/18 accettati.
C3 c2e_valuta --stretta, 3.000 alterazioni: 0 falsi accettati; prove vere 5/10 (invariato).
C4 suite completa: 510 test verdi (4 nuovi in test_prove_2Ed.py); attacchi di test_prove_attacchi respinti.
ADOTTATA.
Scostamento dichiarato: la prima stesura leggeva la precisione del valore dichiarato dal campo JSON (1555.0 = un
decimale) invece che dal testo (1.555 = unità), come invece dice la prereg; con quell'errore C1 dava 7/150. Corretta
l'implementazione per aderire alla regola pre-registrata, non la regola.
Proprietà: la condizione (6) si aggiunge alle precedenti, quindi può solo respingere prove che 2E-c accettava, mai
accettarne di nuove; una precisione più grossolana allarga l'intervallo e riduce le accettazioni (direzione sicura).
Limite: interi scritti già arrotondati (26.211.000) sono letti con incertezza 0,5.
