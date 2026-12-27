# Verifica delle violazioni di riservatezza e di cecità (27 dicembre 2026)

| # | Cosa | Origine | Gravità | Azione |
|---|---|---|---|---|
| 1 | Batteria 2B (12 documenti) pubblicata con chiave e generatore | Mariana, commit di oggi | la batteria non è più cieca | tolta dal repo (resta nella cronologia di GitHub); conservata in privato; pubblicate solo le impronte. Per tarature future serve una batteria nuova |
| 2 | Taratura su codice: stava per essere pubblicata con chiave e risposte grezze | Mariana, bloccato dal controllo automatico | evitata | pubblicati solo esiti aggregati e impronte |
| 3 | Batteria di tipo I general-v1/v2/v3 pubblica con le etichette | ereditata dal motore originale (già pubblica lì) | la taratura del tipo I citata in ogni corsa può essere contaminata | annotata nel registro delle soglie; serve una batteria privata general-v4 |
| 4 | Riferimenti a casi reali di clienti nei commenti e nello storico (numeri di ruolo di una consulenza e di un'asta, nome di una società) | ereditati dal motore originale | riservatezza professionale | sostituiti con descrizioni generiche nella versione corrente; restano nella cronologia e nel repo originale |
| 5 | Dati delle corse reali (consulenza, aste) | analizzati sul computer dell'autore | nessuna fuga: nel repo solo conteggi anonimi | — |
| 6 | Auditor ciechi che leggono file vietati | sotto-agenti di oggi | non verificabile: il file system non registra ogni lettura; nessuna traccia negli script lasciati in /tmp; decisioni coerenti tra corse | regola futura: chiavi fuori dal workspace degli auditor (non solo fuori dalle loro istruzioni) |
| 7 | Auditor che anticipa il valutatore | corsa 2 della taratura su codice | segnale Goodhart, non violazione provata | annotato negli esiti |

Segreti (token, chiavi API), percorsi personali e nomi di file privati: nessuno trovato nel repo.
Cronologia riscritta il 27 dicembre 2026 (su richiesta dell'autore): la batteria 2B e i riferimenti ai casi reali sono
stati tolti da tutti i commit di questo repo (git filter-repo, push forzato). Restano: le copie già scaricate da altri,
le viste in cache di GitHub dei commit vecchi (rimovibili solo con una richiesta al supporto GitHub) e il repo del
motore originale, che non è stato toccato.
