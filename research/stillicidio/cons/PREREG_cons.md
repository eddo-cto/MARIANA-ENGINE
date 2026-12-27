# Pre-registrazione — concrezione con conservazione nel modello senza memoria

25 dicembre 2026, prima dell'esecuzione. Scopo: separare le due cause possibili dell'esito nullo del test con memoria (memoria con azzeramento, oppure regola di conservazione).

## Disegno
- Identico alla prima replica (PREREG_O_replica.md): 60 nodi, 8 genitori, λ = 0, w0 = 0,55, κ = 0,6, h0 = 0,04, T = 40.000, 400 eventi, secanti con corse di 20.000 passi, 20 grafi.
- Unico cambio: nel braccio con concrezione la regola è quella con conservazione (o6.c; stessa regola di o5.c, w_min = 0,1), η = 0,1. Dispersione dei pesi attesa ≈ 0,054 (prova su un grafo).
- Grafi nuovi: semi 15001–15020.
- Nullo: si riusano le 500 estrazioni della prima replica (sim/null_*.json): il disegno del nullo (η = 0 contro η = 0 calibrato, stesso regime) è identico, e i grafi non si sovrappongono. Soglie: −0,0083 / +0,0077.

## Ipotesi confermativa
Differenza stratificata della quota di sovradeterminati, concrezione con conservazione − controllo.
SOSTENUTA se > +0,0077; CONTRARIA se < −0,0083; altrimenti NON RILEVATA.

## Lettura fissata in anticipo
- SOSTENUTA: la conservazione non cancella l'effetto; nel test con memoria lo cancella la memoria.
- NON RILEVATA o CONTRARIA: l'effetto dei test precedenti richiede che i pesi crescano in media sui canali usati; la sola ridistribuzione non basta. (Resta possibile che anche la memoria conti.)
