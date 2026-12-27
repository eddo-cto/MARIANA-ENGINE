# Pre-registrazione — Congettura O nel modello con memoria e concrezione con conservazione

25 dicembre 2026, prima di qualsiasi esecuzione del nullo e dei bracci. Codice: o5.c, driver_mem.py.

## Motivo
Con memoria (λ > 0) e azzeramento la concrezione ordinaria rende il sistema bistabile: nessun regime a parità di attività (vedi il rapporto del 25 dicembre). Su decisione di Edoardo si usa la **concrezione con conservazione**: quando il canale e è efficace guadagna D = η(w_max − w_e), e gli altri canali in ingresso allo stesso nodo cedono D in proporzione al loro margine sopra w_min = 0,1. La somma dei pesi in ingresso resta costante; poi l'erosione verso w0, che conserva anch'essa la somma.

## Modello
60 nodi, 8 genitori, ritardi 1–2, θ = 1, λ = 0,8 con azzeramento, w0 = 0,56, w_max = 0,95, κ = 0,5, δ = 0,001, T = 40.000. Il modello non è monotono: la Proposizione C2 non vale, e la sovradeterminazione si conta per enumerazione esatta (minimalità contro tutti i sottoinsiemi propri), sui soli eventi con 1 ≤ |C_H| ≤ 14 e C_H sufficiente.

## Bracci (20 grafi, semi 13001–13020, 400 eventi per corsa)
- A, controllo: η = 0, h0 = 0,03 (tasso ≈ 0,046).
- C, concrezione con conservazione: η = 0,1, h calibrato al tasso di A con le secanti (corse di 10.000 passi).
- X, pesi finali di C rimescolati a caso tra tutti i canali, congelati (η = 0), h calibrato.

## Ipotesi confermativa (una sola)
Differenza stratificata della quota di sovradeterminati, C − A. Nullo: 500 estrazioni, A contro A' (η = 0, calibrato), grafi da 700.000. SOSTENUTA se sopra il 97,5° percentile; CONTRARIA se sotto il 2,5°; altrimenti NON RILEVATA. Si riporta il p empirico.

## Secondaria pre-registrata
C − X con intervallo bootstrap sui grafi (2000 ricampionamenti): se l'intervallo esclude 0 in positivo, l'effetto dipende da dove stanno i pesi, non solo dalla loro dispersione.

## Descrittive
Quota di eventi esclusi, quota non monotona, tipo di sovradeterminazione (ingressi diretti in eccesso o no), dispersione dei pesi.
