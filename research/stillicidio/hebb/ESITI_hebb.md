# Esiti — deposito causale contro regole più semplici (PREREG_hebb.md, hash in hash_hebb.txt)

40 grafi nuovi, tutti validi (errore di calibrazione massimo 0,15%); tassi tra 0,0472 e 0,0473. Tutti i bracci hanno lo stesso multinsieme di pesi.

| Confronto | valore | IC 95% |
|---|---|---|
| **Cr − Hb (principale)** | −0,0007 | [−0,0053; +0,0040] |
| Hb − X | +0,0202 | [+0,0147; +0,0250] |
| Cr − X | +0,0194 | [+0,0146; +0,0242] |
| Pr − X | +0,0092 | [+0,0049; +0,0132] |
| F − X | +0,0160 | [+0,0109; +0,0208] |
| F − Cr | −0,0033 | [−0,0084; +0,0016] |
| placebo X2 − X | +0,0045 | [−0,0003; +0,0089] |

## Lettura (regola fissata in anticipo)
- Cr − Hb include 0 e Hb − X è sopra 0: **l'effetto si ottiene con una regola hebbiana di coattività; la specificità causale (deposito sul canale che ha trasmesso) non è dimostrata** in questo modello.
- Anche il solo traffico presinaptico (Pr) produce circa metà dell'effetto.
- L'assegnazione per rango riproduce l'effetto di F (F − Cr include 0): il confronto per rango è informativo.
- Limite dichiarato in anticipo: usi efficaci e coattività hanno correlazione di rango ≈ 0,95, quindi in questo modello le due regole sono quasi indistinguibili per costruzione.
- Placebo al limite (+0,0045, intervallo che tocca appena lo 0): nel peggiore dei casi il rumore tra due rimescolamenti è circa un quarto dell'effetto.

## Conseguenza
L'affermazione va ridimensionata, come chiesto anche dalla revisione esterna: allineare i pesi forti ai percorsi ad alta coattività/traffico aumenta la sovradeterminazione di profondità. Non è un effetto proprio della "concrezione causale".
