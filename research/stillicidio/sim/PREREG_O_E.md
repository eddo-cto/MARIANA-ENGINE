# Pre-registrazione — Congetture O (concrezione → opacità) ed E (radicamento)

25 dicembre 2026, prima di qualsiasi esecuzione degli esiti principali. Codice: o.c (simulatore), driver_oe.py (driver e analisi).

## Modello (Definizioni 1⁺, 8, 9 del modello esteso)
- N = 60 nodi; 8 genitori casuali per nodo (senza autoanelli); ritardi 1 o 2 passi, uniformi.
- λ = 0 (nessuna memoria), quindi nessun azzeramento: il modello è monotono e la Proposizione C2 vale.
- θ = 1; peso iniziale w0 = 0,55, quindi servono 2 trasmissioni (k* = 2); w_max = 0,95 < θ (scelta di progetto: con w_max ≥ θ la concrezione renderebbe ogni canale sufficiente da solo, e la sovradeterminazione crescerebbe per costruzione).
- Probabilità di trasmissione p = min(1; κw), κ = 0,6. Erosione δ = 0,001.
- Impulso esterno indipendente per nodo e passo con probabilità h.
- T = 40.000 passi.

## Bracci
- Controllo: η = 0, h0 = 0,04 (tasso ≈ 0,048, circa il 15% di scariche propagate).
- Concrezione: η ∈ {0,02; 0,1}. Per ogni grafo e braccio, h è scelto con il metodo delle secanti (4 iterazioni, T = 20.000, seme separato) in modo che il tasso di scarica dopo il riscaldamento eguagli quello del controllo sullo stesso grafo: si confronta a parità di attività.
- Se per un braccio il tasso non si riesce ad abbassare al bersaglio (fuga verso la saturazione anche con h piccolo), quel braccio è dichiarato **non confrontabile** e non si interpreta.

## Misure
- Eventi: 400 per corsa, estratti nell'ultimo quarto, solo scariche senza impulso proprio.
- C_H: antenati attivi lungo canali che hanno trasmesso, con H = 3.
- Opacità per evento: due eliminazioni greedy con ordini casuali indipendenti; 1 se danno reti diverse. Per |C_H| ≤ 14 anche il numero esatto di reti minimali (enumerazione).
- Statistica principale O: differenza di opacità media tra concrezione e controllo, **stratificata per |C_H|** (strati 1, 2, 3, 4, 5–6, ≥ 7; pesi = frequenze dello strato nel controllo), media su 20 grafi appaiati.
- Secondaria O: stessa differenza per la quota di eventi sovradeterminati (enumerazione esatta, solo |C_H| ≤ 14).
- Statistica E: differenza dell'entropia media dei canali efficaci per nodo nell'ultimo quarto (nodi con almeno 20 usi), concrezione meno controllo.

## Nullo e decisione
- 500 estrazioni nulle: per ognuna, 20 grafi nuovi, entrambi i bracci con η = 0; il secondo braccio passa per la stessa calibrazione con secanti (bersaglio = tasso del primo), così il nullo contiene anche il rumore di calibrazione.
- Esito O per ciascun η: AUMENTA se la differenza supera il 97,5° percentile del nullo, DIMINUISCE se è sotto il 2,5°, altrimenti NESSUN EFFETTO.
- Esito E: RADICAMENTO se la differenza di entropia è sotto il 2,5° percentile del nullo, OPPOSTO se sopra il 97,5°, altrimenti NESSUNO.
- Due η: si riportano entrambi senza correzione; un esito vale come sostegno solo se compare con η = 0,1 e ha lo stesso segno con η = 0,02.
- Si riporta sempre il tasso effettivo dei bracci e la quota di eventi esclusi per |C_H| > 64.

## Collaudo (prima dei bracci principali, su dati sintetici)
1. Proposizione 5: negli eventi con rete unica (enumerazione) i disaccordi devono essere 0.
2. Potenza: braccio con κ = 0,7 contro κ = 0,6, η = 0, stesso h (differenza di sovradeterminazione nota): la statistica deve superare il nullo.
3. Il nullo deve essere centrato in 0 (media entro ±1 errore standard).
Se un controllo fallisce, ci si ferma e si corregge il disegno prima dei bracci principali.

## Limiti dichiarati in anticipo
- Con λ = 0 l'accumulo è solo nello spazio (coincidenze), non nel tempo: è il caso in cui C2 è dimostrata.
- La parità di attività si ottiene abbassando h: la quota di eventi esterni cambia tra i bracci. La stratificazione per |C_H| controlla la dimensione, non la composizione.
- Un esito in simulazione dice come si comporta questo modello, non il mondo.
