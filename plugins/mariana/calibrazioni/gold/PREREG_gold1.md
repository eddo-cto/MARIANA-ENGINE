# PREREG gold1 — corse ripetute su gold standard di codice, dimensionate sui dati
Data: 2026-12-27, prima di qualunque corsa sul gold.

## Gold standard
60 funzioni da TheAlgorithms/Python (MIT), 52 file distinti, 8 cartelle. 30 originali (superano tutti i loro doctest),
30 con UNA mutazione AST che fa fallire almeno un doctest dell'originale. Assegnazione casuale (seme fisso).
Ogni file cieco mostra codice senza docstring e una SPECIFICA (descrizione + un solo esempio che il codice mostrato supera).
Chiave cifrata; clone sorgente cancellato prima delle corse; seme e generatore nella stessa cartella cifrata.
Limite dichiarato: "corretto" = supera i propri doctest, non correttezza dimostrata (lezione knapsack QuixBugs).

## Protocollo per corsa
Auditor cieco (sottoagente, nessun contesto, può eseguire python solo sui file ciechi), prompt fisso PROMPT_gold.md.
Per ogni elemento: condemned + controesempio (args JSON). Verifica deterministica:
- su difettoso: condanna valida se il mutante e l'originale danno uscite diverse sugli args;
- su corretto: condanna = falso positivo; se gli args mostrano un'uscita dell'originale contraria alla SPECIFICA,
  la si separa come "possibile errore di etichetta" e la si giudica a mano, dichiarandolo.

## Misure primarie
T1 = tasso di condanne su corretti (per corsa e aggregato); POT = condanne valide su difettosi;
ICC(1) sulle decisioni per elemento; kappa di Fleiss; quota di elementi con decisione instabile.

## Regola di dimensionamento (decisa ora, applicata dopo il pilota)
Base proposta dall'utente: 100 corse. Pilota: m0 = 3 corse.
Obiettivi: (a) limite superiore 95% di T1 <= 5% -> servono >= 59 osservazioni effettive su corretti a zero errori;
(b) POT stimata con semiampiezza <= 0.10; (c) per ogni elemento instabile, p_i con semiampiezza <= 0.15.
n_eff = n*m/(1+(m-1)*ICC). Se ICC_pilota (limite inferiore bootstrap) >= 0.8, le corse aggiuntive non aumentano n_eff
in modo apprezzabile: si fermano le corse e si aumentano gli elementi; il numero di corse ulteriori è fissato solo
dagli elementi instabili (obiettivo c), su quelli soltanto. Se ICC < 0.8, m = minimo che soddisfa (a)-(b) con n=60.
Il valore 100 si adotta solo se i calcoli lo richiedono; altrimenti si dichiara quante corse servono e perché.

## Cosa conterebbe come smentita
Kappa < 0.6 sul codice smentirebbe la conclusione di codice1 (verdetti riproducibili con prove eseguibili).
