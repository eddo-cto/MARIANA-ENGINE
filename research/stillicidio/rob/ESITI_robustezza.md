# Esiti — robustezza dell'effetto di posizione (PREREG_robustezza.md, hash in hash_rob.txt)

40 grafi nuovi per condizione, 600 eventi per corsa, F (pesi della concrezione congelati nei canali dove si sono formati) contro X (stessi pesi rimescolati), placebo X2 contro X. Statistica: differenza stratificata della quota di sovradeterminati, intervallo bootstrap al 95% sui grafi.

| Condizione | base (X) | F − X | IC 95% | placebo | IC placebo | esito |
|---|---|---|---|---|---|---|
| k* = 2, H = 2 | 0,120 | +0,0032 | [−0,0010; +0,0069] | −0,0024 | [−0,0058; +0,0010] | non sopra 0 |
| k* = 2, H = 3 | 0,278 | +0,0132 | [+0,0083; +0,0181] | −0,0008 | [−0,0058; +0,0039] | sopra 0 |
| k* = 2, H = 5 | 0,391 | +0,0085 | [+0,0021; +0,0153] | −0,0012 | [−0,0062; +0,0038] | sopra 0 |
| k* = 3, H = 2 | 0,115 | +0,0120 | [+0,0046; +0,0194] | −0,0007 | [−0,0064; +0,0051] | sopra 0 |
| k* = 3, H = 3 | 0,257 | +0,0136 | [+0,0078; +0,0192] | +0,0023 | [−0,0045; +0,0095] | sopra 0 |
| k* = 3, H = 5 | 0,330 | +0,0121 | [+0,0033; +0,0214] | +0,0006 | [−0,0067; +0,0078] | sopra 0 |

- Placebo dentro lo zero in tutte le condizioni: tutte valide.
- **Esito pre-registrato: ROBUSTO** (5 condizioni su 6 sopra 0, nessuna sotto 0).
- Anomalia: in k* = 2, H = 2 un grafo (indice 15) è andato in saturazione in tutti i bracci (tassi ≈ 0,98). Senza quel grafo (non pre-registrato): +0,0035 [−0,0007; +0,0074], placebo −0,0022: l'esito della condizione non cambia.
- Esclusioni dall'enumerazione: ≤ 0,2% tranne k* = 3, H = 5 (2,7%). Errori di calibrazione ≤ 0,2% (a parte il grafo in fuga).
- Lettura: l'effetto non dipende da H = 3 né da k* = 2. È più debole dove c'è poca sovradeterminazione di profondità (k* = 2, H = 2), coerente con il meccanismo "le cause a monte diventano sufficienti".
- Limiti: sempre λ = 0 (nessun accumulo), grafi casuali a grado fisso, 60 nodi; intervalli bootstrap, non 500 nulli (scostamento dichiarato).
