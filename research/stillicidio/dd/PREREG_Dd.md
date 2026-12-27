# Pre-registrazione — test D-d: le classi tornano indietro al crescere del guadagno?

25 dicembre 2026, prima dell'esecuzione principale. Codice: dd.c.

## Domanda
Il Corollario 6b (ogni evento passa N → R → S una volta sola al crescere di κ) è dimostrato solo nel modello monotono. Il Lemma A2(b) mostra che con l'azzeramento può fallire. Qui si misura **quanto spesso** fallisce in regimi tipici.

## Modelli (60 nodi, 8 genitori, ritardi 1–2, θ = 1)
- M0, collaudo: λ = 0, nessuna refrattarietà, w = 0,55, h = 0,04, κ di base 0,6 (monotono).
- M1, azzeramento: λ = 0,8 con azzeramento dopo la scarica, w = 0,56, h = 0,03, κ di base 0,5 (tasso ≈ 0,046; due ingressi in passi consecutivi bastano: 0,8 · 0,56 + 0,56 ≥ 1).
- M2, refrattarietà: λ = 0, refrattarietà di 1 passo, w = 0,55, h = 0,04, κ di base 0,6.
Storia generata al κ di base (T = 4000). Il κ di base di M1 è più basso perché con 0,6 il sistema va in fuga.

## Procedura (Definizione 4)
- 5 grafi per modello (semi 1–5), 60 eventi per grafo, estratti a caso nella seconda metà.
- C_H, H = 3: nodi-tempo attivi nella finestra con un cammino temporale verso l'evento (in M1 il cammino può passare per la memoria del nodo). Stessa definizione per i tre modelli.
- Per κ ∈ {0,4; 0,5; …; 1,2}: P_e(C_H; κ) e P_e(∅; κ) con R = 200 ripetizioni a numeri casuali comuni (stesse estrazioni per ogni κ e per i due insiemi).
- Inversione significativa: per due κ adiacenti, test del segno esatto unilaterale sulle differenze appaiate, p < 0,001. Un evento "torna indietro" se ha almeno un'inversione significativa (16 confronti: falsi positivi attesi ≤ 1,6% per evento).
- Classi descrittive con τ = 0,9.

## Collaudo
M0 deve avere zero differenze appaiate negative (monotonia esatta con numeri comuni). Se fallisce, ci si ferma.

## Decisione
Per M1 e M2: INVERSIONI PRESENTI se la quota di eventi con inversione significativa supera l'1,6% con p < 0,01 (test binomiale unilaterale); altrimenti NON RILEVATE. Si riportano anche la quota di eventi la cui sequenza di classi torna indietro e la grandezza mediana dei cali significativi.

## Limiti
Un solo regime per modello; la storia è fissata al κ di base, mentre κ varia solo nella finestra risimulata (come nel Corollario 6c).
