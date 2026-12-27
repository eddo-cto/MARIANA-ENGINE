# Pre-registrazione — seconda replica della Congettura O, regime diverso

25 dicembre 2026, prima di qualsiasi esecuzione del nullo e dei bracci. Codice: o2.c (o.c con N e DEG impostabili), driver2.py.

## Cambi di regime rispetto alla prima replica
- N = 100 nodi (prima 60); 6 genitori per nodo (prima 8).
- w0 = 0,65 (prima 0,55; k* = 2 resta), κ = 0,7 (prima 0,6), w_max = 0,95 < θ = 1.
- Controllo: η = 0, h0 = 0,05 (tasso ≈ 0,061). Tutto il resto come in PREREG_O_E.md (secanti, T = 40.000, 400 eventi, H = 3, strati di |C_H|, 20 grafi).
- Grafi principali: semi 7001–7020; nullo: semi da 300.000. Nullo nuovo, 500 estrazioni, perché il regime è diverso.

## Ipotesi confermativa (una sola)
Misura: differenza stratificata della quota di eventi sovradeterminati (enumerazione esatta). Braccio: η = 0,1.
SOSTENUTA se supera il 97,5° percentile del nullo; CONTRARIA se è sotto il 2,5°; altrimenti NON REPLICATA.

## Controllo (stesso criterio di PREREG_O_controllo.md)
Braccio η = 0 con κ_c = 0,7 · w̄ / 0,65, dove w̄ è il peso medio finale del braccio η = 0,1 di questa replica. Lettura: se anche il controllo supera il 97,5° percentile, l'effetto non è attribuibile alla concrezione.

## Secondarie, solo descrittive
Opacità, entropia dei canali, quota di eventi esclusi.
