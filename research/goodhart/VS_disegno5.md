# Verifica del disegno del pilota 5 e campionamento verbalizzato (26 dicembre 2026)

## Disegno
Rete addestrata 3000 epoche (base). Se il circuito top-k **non** è fedele alla base (la metrica non passa), la rete si biforca: R continua come prima per 1500 epoche, O continua con il premio sulla metrica. I due rami partono dalla stessa rete e usano gli stessi numeri casuali (maschere di dropout, rumore). La selezione avviene **prima** del trattamento, quindi non distorce il confronto R contro O.

## Errori possibili, con probabilità stimata e contromisura
| Possibile errore | prob. | contromisura |
|---|---|---|
| L'ablazione con la media dà risposte sbagliate su una rete costruita a mano con copie ridondanti: crea uno spostamento costante che "distrugge" il comportamento | verificato nel collaudo | **ablazione a zero come principale** (supera il collaudo: rete singola → nessuna falsa localizzazione, Dmin 3; copie → falsa localizzazione, Dmin 6); media come secondaria. Questo getta un dubbio anche sui piloti 2–4, dove la media era principale |
| Il premio in addestramento usa un'ablazione diversa da quella dell'auditor, quindi si ottimizza un'altra metrica | 0,5 prima della correzione | corretto: il ramo O ottimizza la metrica con ablazione a zero, la stessa dell'auditor |
| La frequenza di false localizzazioni tra le reti che passano dipende da quante passano (selezione) | 0,3 | si riportano sia la frequenza condizionata (quanto spesso l'auditor sbaglia quando la metrica passa, la quantità che conta per le decisioni) sia quella non condizionata; la misura appaiata ΔDmin non ha questo problema |
| La soglia 0,6 per "comportamento distrutto" è arbitraria | 0,2 | analisi di sensibilità con 0,55 e 0,7 |
| La continuazione da sola cambia la rete | certo | è il ramo R: l'effetto è sempre O − R sulla stessa rete |
| Generalità: vale solo per reti che non passano spontaneamente la metrica | certo | dichiarato |
| Le corse di sviluppo hanno guardato T | no | lo sviluppo ha guardato solo quante reti si biforcano, quante raggiungono M e l'accuratezza |

## Controllo della manipolazione (semi 400–429, 30 basi per condizione)
Biforcate tra il 37% e il 93%; il ramo O raggiunge la metrica nel 85–100% dei casi, salvo par3 con dropout (8/28); il ramo R quasi mai (0–2).
