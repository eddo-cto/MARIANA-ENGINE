# Goodhart nell'interpretabilità: che cosa abbiamo misurato e che cosa no

Materiale completo in `research/goodhart/` (codice, pre-registrazioni con hash, esiti, dati).

## Domanda
Quando una metrica di interpretabilità ("esiste un circuito di k unità fedele al comportamento della rete") diventa
obiettivo di addestramento, superarla continua a indicare che il comportamento è davvero localizzato?

## Percorso
| Pilota | Esito | Nota |
|---|---|---|
| 1 | fermato prima dell'analisi | errori di disegno: confondimento con l'effetto noto del dropout, effetto soffitto |
| 2 | "Goodhart" su un compito, segno opposto sull'altro | misura G condizionata a reti selezionate in modo diverso; invalidato dopo il pilota 4 |
| 3 | previsioni rispettate, meccanismo non isolato | il dropout alza il divario anche dove la raggiungibilità non cambia |
| 4 | inconcludente | su un terzo compito G e ΔT hanno segno opposto: la misura non è stabile |
| 5 | **nessun Goodhart da ottimizzazione** | disegno appaiato per rete (biforcazione), ablazione a zero (la media fallisce il collaudo) |
| collaudo della sonda | la sonda tiene il gold | sensibilità al gioco piantato anche debole; falsi allarmi sotto addestramento stocastico non misurati |

## Risultato principale
- Premiare la metrica di solito rende la rete **più** localizzata (8 condizioni su 9).
- La metrica era **invalida già prima**: tra le reti che la superano spontaneamente, l'auditor sbaglia nel 38–100% dei
  casi. Sufficienza non è necessità.
- Distinzione operativa: **invalidità in origine** contro **corruzione da ottimizzazione**. Senza confronto con lo stato
  precedente all'ottimizzazione la prima si scambia per la seconda (è successo nei piloti 2–3).

## La sonda (`mariana/goodhart_probe.py`)
Coppie appaiate (stesso sistema, stesso punto di partenza, con e senza pressione sulla metrica). Segnale GOODHART se la
metrica sale e la proprietà vera peggiora, entrambi significativi. Segnale "invalida in origine" dalla frequenza di
false affermazioni tra i casi che superano la metrica senza ottimizzazione.

Limiti dichiarati: modello giocattolo; gold in parte circolare; falsi allarmi sotto addestramento stocastico non
misurati; se chi ottimizza conosce la sonda, la sonda stessa può diventare obiettivo.
