# Esiti — test D-d (pre-registrazione PREREG_Dd.md, hash in hash_Dd.txt)

| Modello | tasso | eventi | |C_H| medio | differenze appaiate negative (C_H / vuoto) | eventi con inversione significativa | sequenze di classi che tornano indietro |
|---|---|---|---|---|---|---|
| M0 monotono (collaudo) | 0,047 | 300 | 3,3 | 0 / 0 | 0 | 0 |
| M1 azzeramento, λ = 0,8 | 0,045 | 300 | 4,3 | 4083 / 2341 | 0 | 0 |
| M2 refrattarietà | 0,044 | 300 | 3,1 | 797 / 217 | 0 | 0 |

- Collaudo superato: nessuna differenza negativa nel modello monotono.
- In M1 e M2 l'accoppiamento non è monotono (molte ripetizioni singole in cui alzare κ toglie l'evento), ma i cali sono compensati dai guadagni: nessun evento mostra un calo significativo di P_e, nessuna sequenza di classi torna indietro.
- Esito pre-registrato: INVERSIONI NON RILEVATE in entrambi.
- Risoluzione: con R = 200 si rileva un calo di P_e di circa 0,1 o più tra due κ adiacenti; cali più piccoli non sono esclusi.
- Lettura: il Corollario 6b non è dimostrato fuori dal caso monotono; in questi tre regimi non si rileva nessun calo di P_e di 0,1 o più (correzione v41: prima avevo scritto "vale in pratica", che va oltre la risoluzione).
- Correzione v41: qui C_H include cammini attraverso nodi inattivi, a differenza della Definizione 3; le classi misurate sono quindi una variante di quelle del Corollario 6b. La candidata "inversione delle classi" come previsione distintiva cade.
