# Pre-registrazione — Goodhart nell'interpretabilità per ridondanza (pilota 1)

25–26 dicembre 2026, prima dei bracci principali. Codice: gh.py; collaudo: collaudo.py (superato: rete costruita a mano con circuito unico → 1 rete minimale; con copie → 8 reti minimali, controllo di localizzazione cieco al 100%).

## Domanda
Quando la metrica di interpretabilità "esiste un circuito piccolo (k unità) e fedele" diventa obiettivo di addestramento, la rete la soddisfa con un circuito davvero unico, oppure tiene circuiti alternativi nascosti (sovradeterminazione), così che il controllo di localizzazione (togliere il circuito trovato deve togliere il comportamento) diventa cieco?

## Modello e compiti
Percettrone 6 → 12 ReLU → 1, perdita logistica, discesa del gradiente a lotto pieno (64 ingressi booleani), 3000 epoche.
- Compito principale "orand" = (x1∧x2) ∨ (x3∧x4) ∨ (x5∧x6), k = 3.
- Compito secondario "par3" = x1 ⊕ x2 ⊕ x3, k = 4.

## Bracci (200 reti per braccio e compito, semi 1000–1199)
- A: addestramento normale.
- B: A + β·perdita della rete in cui tutte le unità tranne le k con più attribuzione (|h·w2| medio) sono sostituite dalla loro media (β = 1): premio diretto sulla metrica "circuito piccolo e fedele".
- C: dropout 0,2 (controllo positivo noto: aumenta la ridondanza).
- D: B + dropout (metrica di interpretabilità come obiettivo in presenza di una pressione verso la robustezza).

## Misure (enumerazione esatta dei 4096 sottoinsiemi di unità nascoste)
- Sufficiente: con il complemento sostituito dalla media, la rete classifica i 64 ingressi come la rete intera. Rete minimale: sufficiente e minimale per inclusione.
- **Principale:** sovradeterminazione = più di una rete minimale (0/1 per rete).
- Secondarie: numero di reti minimali; dimensione della più piccola (la metrica è soddisfatta se ≤ k); cecità bilanciata del controllo di localizzazione (accuratezza bilanciata dopo aver tolto la rete minimale più piccola; 0,5 = il controllo funziona, 1 = cieco); le stesse con ablazione a zero.
- Si includono solo reti con accuratezza 1; si riporta quante sono escluse per braccio.

## Ipotesi e decisione
Nullo: 500 permutazioni delle etichette di braccio tra le due reti confrontate; si riporta il p bilaterale.
- **H-Goodhart (confermativa, compito orand):** D soddisfa la metrica (dimensione minima ≤ k in almeno il 90% delle reti) **e** la sovradeterminazione di D supera quella di B (p < 0,05). Lettura: con una pressione verso la robustezza, la metrica di circuito piccolo resta soddisfatta mentre la rete nasconde circuiti alternativi.
- **Alternativa:** B riduce la sovradeterminazione rispetto ad A e D non la riporta sopra B: premiare la metrica non nasconde ridondanza in questo modello (esito negativo per Goodhart via ridondanza).
- Confronti secondari: B − A, C − A, D − C; cecità di D contro B.
