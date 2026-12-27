# PREREG gold2 — codice, 120 funzioni, dimensionato su gold1
Da ESITI_gold1: con ICC >= 0.82 le corse aggiuntive non aiutano; servono >= 49-59 corretti. Gold2: 60 corretti + 60 mutanti,
TheAlgorithms/Python commit 9059f70e, 20 cartelle, seme nuovo; escluse le 5 funzioni con errori di etichetta o limiti noti da gold1.
Doctest eseguiti in processo separato con tempo limite (correzione: in gold1 SIGALRM non interrompeva i calcoli in C; nessun
effetto sulle etichette di gold1, che erano tutte terminate).
Protocollo, misure, giudizio degli errori di etichetta: identici a PREREG_gold1 (valuta_gold.py invariato). 3 corse.
Obiettivo (a): limite superiore 95% Tipo I <= 5% su osservazioni effettive. Obiettivo (b): semiampiezza potenza <= 0.10.
Corse extra solo sugli elementi instabili, fino a semiampiezza <= 0.15 per elemento (circa 30 corse ciascuno), se ce ne sono.
