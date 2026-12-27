# Esiti — Congetture O ed E (pre-registrazione PREREG_O_E.md, hash in hash_OE.txt)

## Collaudo
- Proposizione 5: 0 disaccordi sugli eventi con rete unica, in tutte le corse (nullo compreso).
- Nullo (500 estrazioni): media opacità +0,0002 (e.s. 0,0002), centrato.
- Potenza (κ 0,7 contro 0,6): opacità +0,0099 contro 97,5° percentile del nullo +0,0089, rilevata di poco; sovradeterminazione +0,0014, non rilevata.

## Bracci principali (20 grafi appaiati, tassi pareggiati: scarto massimo 1,1%)
| | nullo 2,5–97,5% | η = 0,02 | η = 0,1 | esito |
|---|---|---|---|---|
| O, opacità stratificata (principale) | −0,0085 / +0,0089 | −0,0009 | +0,0052 | NESSUN EFFETTO |
| O, sovradeterminazione esatta (secondaria) | −0,0083 / +0,0077 | +0,0040 | +0,0119 | AUMENTA con η = 0,1, stesso segno con 0,02 (secondaria) |
| E, entropia dei canali | −0,0022 / +0,0023 | −0,0073 | −0,0249 | RADICAMENTO con entrambi |
Peso medio finale: 0,565 (η = 0,02) e 0,625 (η = 0,1), da 0,55.

## Lettura
- La Congettura O, sulla misura pre-registrata, non è sostenuta. La misura secondaria va nella direzione dell'idea originaria, ed è coerente in grandezza con il valore di opacità (+1,2 punti di sovradeterminazione dovrebbero dare circa +0,5 punti di opacità con due reti): l'opacità con due soli ordini è uno stimatore troppo rumoroso. Errore di disegno: andava scelta come principale la sovradeterminazione esatta, o più ordini per evento. Il risultato secondario resta esplorativo.
- La Congettura E è sostenuta, ma non è distintiva: è il comportamento atteso di ogni regola di rinforzo.
- Tutto vale in questo modello (λ = 0, monotono, N = 60, w_max < θ).

## Replica pre-registrata (PREREG_O_replica.md): sovradeterminazione esatta come misura principale, grafi nuovi
| | soglie del nullo | η = 0,02 | η = 0,1 | esito |
|---|---|---|---|---|
| Sovradeterminazione (principale) | −0,0083 / +0,0077 | +0,0008 | +0,0118 | SOSTENUTA (regola pre-registrata) |
| Opacità | −0,0085 / +0,0089 | −0,0111 | +0,0012 | η = 0,02 sotto il nullo: non spiegato, probabile caso tra molte statistiche |
| Entropia (E) | −0,0022 / +0,0023 | −0,0063 | −0,0213 | radicamento replicato |
Eventi esclusi dall'enumerazione: 0% in entrambi i bracci.

## Controllo pre-registrato (PREREG_O_controllo.md): pesi più forti in modo uniforme, stessa trasmissione media del braccio η = 0,1
Sovradeterminazione +0,0005 (dentro il nullo). L'aumento non viene da pesi più forti in media ma da come la concrezione li distribuisce: canali usati più forti.

## Lettura aggiornata
- Congettura O, nella forma della sovradeterminazione: sostenuta in questo modello, con concrezione forte (η = 0,1). Con η = 0,02 l'effetto è nullo nella replica e piccolo nel primo giro: l'effetto c'è solo quando i pesi si spostano in modo apprezzabile (0,55 → 0,62).
- Nella forma dell'opacità (due ordini casuali) non è sostenuta: lo stimatore è troppo rumoroso con questi campioni.
- Grandezza: circa +1,2 punti percentuali di eventi sovradeterminati, su una base di circa 22%.
- Correzioni v41. La forma "sovradeterminazione" della congettura è stata scelta dopo il primo giro, dove era solo secondaria: il primo giro conta come esplorativo e il sostegno confermativo viene da una sola replica, e di fatto da un solo braccio (η = 0,1); la condizione "stesso segno con η = 0,02" era debole. L'opacità sotto il nullo con η = 0,02 va letta tenendo conto che sono state guardate circa 15 statistiche: circa 0,75 superamenti del nullo bilaterale al 5% sono attesi per caso; non la interpreto.
