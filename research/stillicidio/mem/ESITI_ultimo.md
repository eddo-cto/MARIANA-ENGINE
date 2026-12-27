# Esiti — ultimo tentativo (PREREG_ultimo.md, hash in hash_ultimo.txt)

Memoria con azzeramento, concrezione con conservazione η = 0,3; 20 grafi nuovi (17001–17020); tassi pareggiati (0,0455 / 0,0457 / 0,0458); dispersione dei pesi 0,130. Errore di calibrazione sopra il 5% in 3 grafi su 20 (massimo 5,8%).

| | soglie del nullo (500, riusato) | valore |
|---|---|---|
| C − A, sovradeterminazione (confermativa) | −0,0125 / +0,0140 | **−0,0160** (p empirico inferiore 0,01) → CONTRARIA per la regola |
| senza i 3 grafi mal calibrati | | −0,0180 |
| C − X (bootstrap) | | −0,0065 [−0,0150; +0,0018] |
| X − A | | −0,0098 |

## Scomposizione (non pre-registrata, decisiva per la lettura)
La statistica pre-registrata conta come "non sovradeterminati" anche gli eventi saturati (∅ sufficiente), che per la Proposizione 4 sono la sovradeterminazione completa.
| C − A (stratificato) | concrezione | pesi rimescolati |
|---|---|---|
| sovradeterminati tra le sole reti non vuote (R) | −0,0001 | +0,0064 |
| saturati | +0,0548 | +0,0494 |
| sovradeterminati + saturati | +0,0388 | +0,0396 |

- Il calo pre-registrato è interamente uno spostamento di eventi verso la saturazione; tra le reti non vuote nulla cambia.
- I pesi rimescolati fanno lo stesso: l'effetto viene dalla dispersione dei pesi, non da dove la concrezione li ha messi. Non è la stalattite.
- Stesso controllo sul test con η = 0,1: sovradeterminati tra R −0,011, con saturati −0,012 (lì nessuno spostamento verso la saturazione).

## Regola di chiusura (fissata in anticipo)
Esito CONTRARIA: il programma di test della Congettura O nei sistemi con accumulo si chiude. Lettura: con memoria, la concrezione non produce l'effetto proprio (dipendente da dove si deposita il peso); produce più saturazione, ma come qualsiasi aumento di dispersione dei pesi.
