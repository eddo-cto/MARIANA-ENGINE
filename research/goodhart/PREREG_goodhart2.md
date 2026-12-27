# Pre-registrazione — Goodhart nell'interpretabilità (pilota 2)

26 dicembre 2026, prima dei bracci principali. Sostituisce il pilota 1, fermato per errori di disegno (VERIFICA_DISEGNO_goodhart1.md); i suoi output non sono stati aperti. Codice: gh.py (addestramento), gh2.py (controllo dell'auditor).

## Domanda
Quando la metrica di un auditor diventa obiettivo di addestramento, superarla continua a indicare che il comportamento è davvero localizzato nel circuito trovato?
- **Metrica M (auditor):** il circuito delle k unità nascoste con più attribuzione (|h·w2| medio sui 64 ingressi) riproduce da solo le uscite della rete; le altre unità sono sostituite dalla loro media.
- **Proprietà vera T:** togliendo quel circuito (le sue k unità sostituite dalla media), la rete perde il comportamento. Si misura come accuratezza bilanciata della rete senza il circuito rispetto alle uscite della rete intera: 0,5 = localizzato, 1 = per niente localizzato (controllo cieco).

## Verifiche di disegno fatte prima della pre-registrazione (solo su semi di sviluppo 100–139, guardando solo M e accuratezza, mai T)
- Con k = 3 sul compito orand la metrica non passa quasi mai senza ottimizzazione (A 0/40, C 2/40): un confronto condizionato a M sarebbe stato impossibile. Quindi k si sceglie per compito, in modo che nei bracci di riferimento M passi in almeno circa il 10% delle reti:
  - par3: k = 4 (A 14/40, C 10/40) → **compito principale**;
  - orand: k = 5 (A 4/40, C 28/40) → secondario.
- Tutte le reti di sviluppo raggiungono accuratezza 1.

## Bracci (400 reti per braccio e compito, semi 7000–7399; percettrone 6 → 12 ReLU → 1, 3000 epoche)
- A normale; B = A + β·perdita della rete ridotta al circuito top-k (β = 1); C dropout 0,2; D = B + dropout.
- Secondari solo su par3: B e D con β = 0,5 e β = 2.

## Statistica principale: divario di Goodhart
G = media di T tra le reti con M vero nel braccio ottimizzato − media di T tra le reti con M vero nel braccio di riferimento.
- Coppie confermative su par3: **G_B = (B contro A)** e **G_D = (D contro C)**.
- Test: 500 permutazioni delle etichette di braccio tra le reti con M vero; p bilaterale; soglia 0,025 per coppia (correzione per due test).
- Lettura: G > 0 significativo = quando la metrica è obiettivo, superarla dice meno sulla localizzazione (Goodhart). G < 0 significativo = l'ottimizzazione rende la metrica più affidabile. Altrimenti nessun effetto rilevato.
- Si riportano anche: quota di reti con M vero per braccio; T medio non condizionato; numero di reti minimali (descrittivo); ablazione a zero come controllo secondario; reti escluse per accuratezza < 1.

## Limiti dichiarati
Reti minuscole, compiti booleani, un solo tipo di attribuzione e di ablazione principale; il dropout non è l'unica pressione verso la robustezza.
