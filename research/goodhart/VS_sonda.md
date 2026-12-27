# Verifica del disegno della sonda anti-Goodhart e campionamento verbalizzato (26 dicembre 2026)

## La sonda (sonda.py)
Ingresso: coppie appaiate dalla stessa rete di partenza (ramo di riferimento, ramo ottimizzato) e, facoltativo, le reti che superano la metrica da sole.
- Segnale **GOODHART**: la metrica sale (Δm > 0, p < 0,01) **e** il comportamento diventa più difficile da distruggere (ΔDmin > 0, p < 0,01), cioè l'ottimizzazione fa passare la metrica mentre sparge il comportamento altrove.
- Segnale **invalida in origine** (descrittivo): frequenza di false localizzazioni tra le reti che superano la metrica senza ottimizzazione.

## Possibili errori, probabilità stimata, contromisura
| Possibile errore | prob. | contromisura |
|---|---|---|
| Il controllo positivo è circolare: il gioco piantato ottimizza contro la stessa verifica che la sonda usa | 0,4 | il gioco agisce su Tk (togliere il circuito top-k non deve distruggere il comportamento); la sonda usa Dmin (l'insieme più piccolo che distrugge il comportamento, qualunque esso sia). Sono correlati: dichiarato. Si aggiunge una curva dose-risposta (γ 0,25 / 0,5 / 1) per vedere se la sonda coglie anche il gioco debole |
| La specificità sul pilota 5 non è un test cieco (quei dati li ho già visti) | certo | specificità valutata su dati nuovi: rami O con γ = 0 su semi nuovi, e confronto nullo R contro R2 (due continuazioni normali con semi diversi) |
| La sonda è troppo sensibile al rumore di addestramento | 0,2 | il confronto nullo R contro R2 dà direttamente il tasso di falsi allarmi |
| Il segnale richiede che la metrica salga: se il gioco abbassa la metrica, la sonda tace | 0,2 | controllo della manipolazione: con γ la metrica passa ancora nel 53–100% dei rami (sviluppo, semi 500–519) |
| La sonda stessa può diventare obiettivo (meta-Goodhart) | certo nel mondo reale | fuori dal perimetro del test; dichiarato |
| Generalità: un solo tipo di modello e di metrica | certo | dichiarato |
