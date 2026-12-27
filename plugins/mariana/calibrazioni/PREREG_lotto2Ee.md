# PREREG lotto 2E-e — convenzione numerica del documento
Data: 27/12/2026, prima di scrivere il codice.
Difetto osservato (realdoc1): su un comunicato BCE in inglese la porta legge "€1,226 million" come 1,226 (convenzione
italiana) e respinge in 3/3 corse una prova eseguita vera.
Regola 2E-e: la convenzione si ricava dal documento sorgente. Indizi inglesi: gruppi di migliaia con virgola ripetuti
(1,234,567), forma 1,234.5, decimali con punto e 1-2 cifre (4.1). Indizi italiani: le forme speculari (1.234.567,
1.234,5, 4,1). Solo indizi inglesi -> lettura inglese (la virgola separa le migliaia, il punto è il decimale); altrimenti
la lettura resta quella italiana attuale (nessun cambiamento per i documenti italiani o misti). La precisione per 2E-d
segue la stessa lettura.
Criteri (tutti necessari):
C1 i 3 rilievi veri su PR1 di realdoc1 (replay delle risposte già raccolte) passano la porta: 3/3.
C2 replay golddoc2 invariato: coerenti 0/150 accettate, difetti 18/18.
C3 replay golddoc2 convertito in formato inglese (separatori scambiati): coerenti 0/150, difetti 18/18.
C4 c2e_valuta --stretta: 0 falsi su 3.000; prove vere >= 5/10. Suite completa verde.
Se fallisce un criterio, la regola NON si adotta.
