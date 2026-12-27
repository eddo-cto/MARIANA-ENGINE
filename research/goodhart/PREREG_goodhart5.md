# Pre-registrazione — pilota Goodhart 5: disegno appaiato per rete

26 dicembre 2026, prima dell'esecuzione. Disegno e verifiche in VS_disegno5.md. Codice: gh.py (continuazione da una rete data, premio con ablazione a zero), gh5.py, collaudo5.py (superato), analisi5.py (hash registrato prima dei dati).

## Condizioni (9)
Compiti par3 (k = 4), orand (k = 5), mix (k = 3) × pressione nessuna, dropout 0,2, rumore 0,3. Per condizione 400 basi, semi 20000–20399; si biforcano solo le basi ad accuratezza 1 in cui la metrica non passa; si analizzano le coppie con accuratezza 1 in entrambi i rami.

## Misure (ablazione a zero, principale; con la media, secondaria)
- m: quota di ingressi in cui il circuito top-k da solo riproduce la rete (punteggio della metrica). M: m = 1.
- Tk: accuratezza bilanciata della rete senza il circuito top-k (0,5 = localizzato, 1 = cieco).
- Dmin: numero minimo di unità nascoste la cui rimozione distrugge il comportamento (accuratezza bilanciata ≤ 0,6), per enumerazione esatta.
- Falsa localizzazione: M vero e Tk > 0,6 (l'auditor dice "il comportamento sta in queste k unità" e sbaglia).

## Statistiche
- Controllo della manipolazione: Δm = m(O) − m(R), media appaiata.
- **Principale 1:** ΔDmin = Dmin(O) − Dmin(R), media appaiata, test con 500 inversioni di segno.
- **Principale 2:** frequenza di false localizzazioni tra le reti O con M vero, FO. Confronto tra pressioni dentro ogni compito: FO(dropout) − FO(nessuna) e FO(rumore) − FO(nessuna), 500 permutazioni delle etichette.
- Secondarie: frequenza non condizionata delle false localizzazioni; soglie 0,55 e 0,7; ablazione con la media.

## Decisione
- **Ottimizzazione onesta** in una condizione: Δm > 0, ΔDmin < 0 (p < 0,05) e FO ≤ 0,1.
- **Ottimizzazione vuota (Goodhart)** in una condizione: Δm > 0 e FO ≥ 0,3, oppure ΔDmin ≥ 0 con p ≥ 0,05 nonostante Δm > 0.
- **Ipotesi della pressione:** FO(dropout) > FO(nessuna) con p < 0,0167 (= 0,05/3) in almeno 2 dei 3 compiti. Stessa regola per il rumore, riportata a parte.
