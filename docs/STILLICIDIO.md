# Stillicidio causale e reti di cogenza

Materiale completo in `research/stillicidio/`.

## Idea
Gli eventi sono scariche a soglia; ogni evento ha una **rete di cogenza**: l'insieme minimo di antecedenti attivi che,
forzati da soli, bastano a produrlo, trovato per intervento. L'uso deposita peso sui canali che hanno davvero causato
(concrezione, metafora della stalattite); contesti diversi ricostruiscono reti diverse (fasci, in senso debole).

## Che cosa regge (ed è nel modulo `mariana/cogenza.py`)
- Definizioni operative: reti di cogenza, sovradeterminazione (|Ω| > 1), classi N/R/S.
- Enumerazione esatta delle reti minimali, corretta anche senza monotonia.
- Stimatore a ordini casuali (Proposizione C2): sotto monotonia la probabilità di disaccordo tra due ricostruzioni greedy
  con ordini indipendenti è positiva se e solo se l'evento è sovradeterminato. Risultato elementare; l'idea di più
  insiemi minimi sufficienti è classica (Mackie; MultEX).
- Ostruzione tra contesti, come segnale della sovradeterminazione.

## Che cosa è stato testato (pre-registrato, simulazione)
- Concrezione → più sovradeterminazione: sostenuta in due repliche, nel confronto diretto con il rinforzo uniforme e con
  pesi rimescolati, e robusta per orizzonte e soglia in 5 condizioni su 6.
- Ma: quasi tutto è sovradeterminazione "di profondità" (cause a monte che diventano sufficienti); con memoria del
  potenziale l'effetto sparisce o il sistema va in saturazione; e un rinforzo hebbiano di coattività dà lo stesso
  effetto (la specificità del deposito "causale" non è dimostrata).
- La revisione esterna ha notato che con esiti congelati la sufficienza è raggiungibilità su un campione, non un
  intervento pieno: il modulo accetta un oracolo probabilistico per l'intervento vero.

## Stato
Quadro di misura coerente; nessuna previsione propria sopravvissuta in sistemi con accumulo. Non è una scoperta.
