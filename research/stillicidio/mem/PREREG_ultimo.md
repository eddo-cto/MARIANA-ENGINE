# Pre-registrazione — ultimo tentativo: memoria con concrezione con conservazione più forte

25 dicembre 2026, prima dell'esecuzione. Origine: campionamento verbalizzato dopo il test con memoria. Ipotesi scartata troppo presto: nel test con memoria la concrezione era debole (dispersione dei pesi 0,052), e senza memoria la conservazione già dimezzava l'effetto; l'esito nullo potrebbe venire dalla potenza, non dalla memoria.

## Disegno
Identico a PREREG_mem.md (o5.c, regime, calibrazione, 400 eventi, 20 grafi, braccio X con pesi rimescolati), con due cambi:
- η = 0,3 (dispersione attesa dei pesi a parità di attività ≈ 0,13–0,14, circa 2,7 volte il test precedente; prova di stabilità: nessuna fuga per h tra 0,024 e 0,028 su 3 grafi);
- grafi nuovi, semi 17001–17020.
Nullo: si riusano le 500 estrazioni di PREREG_mem.md (stesso disegno A contro A' con η = 0, stesso regime; grafi da 700.000). Soglie: −0,0125 / +0,0140.

## Ipotesi confermativa
C − A, differenza stratificata della quota di sovradeterminati. SOSTENUTA se > +0,0140; CONTRARIA se < −0,0125; altrimenti NON RILEVATA. Secondaria: C − X con bootstrap sui grafi.

## Regola di chiusura fissata in anticipo
Se NON RILEVATA o CONTRARIA, il programma di test in simulazione della Congettura O nei sistemi con accumulo si chiude, e la teoria si scrive con l'ambito ristretto ai sistemi senza memoria.
