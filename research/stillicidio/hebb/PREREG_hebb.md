# Pre-registrazione — il deposito "sul canale che ha causato" contro regole più semplici

25 dicembre 2026, prima dell'esecuzione. Origine: rilievo V05 del giro v44 (accusa vinta).

## Domanda
L'effetto di posizione (pesi della concrezione nei canali usati contro gli stessi pesi rimescolati) richiede che il peso stia sui canali che hanno **trasmesso causalmente**, o basta metterlo sui canali con **coattività** hebbiana (pre e post attivi) o con più **traffico presinaptico**?

## Disegno (regime k* = 2, H = 3 della robustezza; o9.c = o8.c più conteggi per canale; 40 grafi nuovi, semi 31001–31040)
Per ogni grafo: concrezione causale η = 0,1, calibrata, T = 40.000; si salvano i pesi finali w e, per ogni canale e dopo il riscaldamento, tre conteggi: usi efficaci (trasmissione riuscita e scarica del ricevente senza impulso proprio), coattività (pre attivo al ritardo giusto e ricevente scarica senza impulso proprio, anche senza trasmissione riuscita), attività del presinaptico.
Bracci, tutti con **lo stesso multinsieme di pesi** w, congelati, calibrati al tasso del controllo, 600 eventi:
- F: w com'è;
- Cr: w riassegnato per rango degli usi efficaci;
- Hb: w per rango della coattività;
- Pr: w per rango dell'attività presinaptica;
- X, X2: due rimescolamenti casuali.
Nota dal collaudo su un grafo: la correlazione di rango tra usi efficaci e coattività è 0,95, quindi la potenza per distinguere Cr da Hb è bassa per costruzione.

## Statistiche (stratificate per |C_H|, bootstrap al 95% sui grafi)
- Principale: Cr − Hb.
- Secondarie: Hb − X, Pr − X, Cr − X, F − X, F − Cr; placebo X2 − X (deve includere 0).

## Lettura fissata in anticipo
- Cr − Hb con intervallo sopra 0: la specificità causale è sostenuta.
- Cr − Hb con intervallo che include 0 e Hb − X sopra 0: l'effetto è ottenibile con una regola hebbiana; **la specificità causale non è dimostrata** in questo modello.
- Pr − X sopra 0: anche il solo traffico presinaptico basta in parte.
- Cr − X che include 0: l'assegnazione per rango non riproduce l'effetto di F, e il confronto per rango non è informativo.
