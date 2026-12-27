# Esiti — Congettura O con memoria e concrezione con conservazione (PREREG_mem.md, hash in hash_mem.txt)

20 grafi (13001–13020), 400 eventi per corsa, tassi pareggiati (A 0,0453; C 0,0458; X 0,0456; scarto massimo di calibrazione 3,4%). Dispersione dei pesi in C: 0,052 (paragonabile allo 0,045 dei test senza memoria).

| | nullo 2,5–97,5% (500) | valore | esito |
|---|---|---|---|
| C − A, sovradeterminazione (confermativa) | −0,0125 / +0,0140 | −0,0063 | **NON RILEVATA** (p empirico unilaterale 0,83) |
| C − X (secondaria, bootstrap) | | −0,0111 [−0,0223; +0,0004] | intervallo include 0, quasi interamente negativo |
| X − A (descrittiva) | | +0,0056 | |

Descrittive: sovradeterminati A 0,267, C 0,254, X 0,264; non monotoni 0,7–1,2%; saturati 10–11%; esclusi ≤ 0,7%; tra i sovradeterminati con ingressi diretti in eccesso circa 3%. Nel nullo 5 estrazioni su 500 hanno errore di calibrazione sopra il 5%; escludendole le soglie restano −0,0124 / +0,0140 (controllo v43).

## Lettura
- In questo modello la Congettura O non è sostenuta; la stima puntuale va nella direzione opposta.
- Limite di disegno: rispetto ai test precedenti cambiano insieme due cose, la memoria con azzeramento e la regola di conservazione. Non si può dire quale delle due cancelli l'effetto. Il test che separa le due è la concrezione con conservazione nel modello senza memoria.
- Il nullo è circa due volte più largo che senza memoria: un effetto della stessa grandezza (+0,01) qui non sarebbe stato rilevato con sicurezza. Ma la stima osservata è negativa, non un positivo debole.
