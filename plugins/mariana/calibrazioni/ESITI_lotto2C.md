# Esiti — lotto 2C (27 dicembre 2026). Pre-registrazione: PREREG_lotto2C.md (hash verificato).

## S1 — prove eseguite: NON ADOTTATA (criterio fallito)
35 prove `execution` retrocesse nella batteria. Falsi accettati su prove alterate (criterio: 0):
| Regola | Accettate | Falsi accettati |
|---|---|---|
| pre-registrata (almeno un operando ancorato) | 22/35 | 72/180 |
| variante: tutti gli operandi ancorati | 14/35 | 14/174 |
Scostamento dichiarato: il primo test alterava solo la prima espressione di ogni prova; quelle con più espressioni
restavano "vere". Corretto (tutte le espressioni alterate) e rieseguito; entrambi i risultati in `c2c_esito_S1.json`.
**Difetto di concetto, emerso dai casi accettati**: S1 verifica che un conto sia giusto, non che contraddica il
documento. Su un documento valido, `100*8/1 = 800` ricalcola esattamente ciò che il documento dice: S1 lo avrebbe
"ancorato" come prova d'accusa. Una porta di aderenza per i ricalcoli deve controllare la **contraddizione**: il
valore che il documento dichiara (letterale nel testo) contro il valore ricalcolato.

## S2 — citazioni brevi uniche con cifre: NON ADOTTATA (criterio fallito per poco)
Falsi ancoraggi (metodo C2, 4.000 frammenti per lunghezza): L=12 limite superiore 1,01% (> 1%); L=16 0,43%; L=20
0,18%; L=29 0,10%. Sulle 4 citazioni reali brevi vere: solo 2 contengono cifre (le altre 2 sarebbero ancora scartate).

## Lettura
La pre-registrazione ha impedito di adottare una correzione con un buco concettuale (S1). Le versioni corrette sono
pre-registrate nel lotto 2D prima di essere valutate.
