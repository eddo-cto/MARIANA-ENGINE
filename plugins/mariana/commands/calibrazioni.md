---
description: Stato di taratura delle soglie di Mariana e procedura per tararne una nuova.
---
# /calibrazioni — registro e procedura

1. Leggi `mariana/soglie.py` e riporta per ogni soglia valore e stato (TARATA, TARATA_CON_LIMITI, NON_TARATA,
   SOLO_REGISTRO). Una soglia NON_TARATA va citata come ipotesi.
2. Per tararne una: pre-registrazione con criterio di decisione e hash (`calibrazioni/PREREG_*.md`), nullo con
   estrazioni ripetute, collaudo su casi noti, esecuzione, esiti con scostamenti dichiarati (`calibrazioni/ESITI_*.md`),
   aggiornamento del registro e test che allinea registro e codice.
3. Prima di ogni passo verifica esplicitamente se il disegno è sbagliato e dillo.
