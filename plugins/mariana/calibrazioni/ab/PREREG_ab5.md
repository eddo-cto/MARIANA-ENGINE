# PREREG ab5 — conferma delle regole di difesa a valle su una batteria nuova (registrato prima che la batteria esista)
Regole congelate: mariana/difesa_valle.py (hash in hash_prereg_ab5.sha256), formulate dopo ab4 e qui sottoposte a conferma.
Contro l'auto-influenza:
- la batteria realdoc5 la sceglie e la costruisce un progettista separato (Sonnet) che non conosce Mariana, le regole, ab1-ab4;
  sceglie lui documenti reali pubblicati nel 2025-2026, esclusi quelli già usati;
- un controllore separato verifica chiave e marcatori; il coordinatore non legge documenti né chiave prima della valutazione;
- i prompt degli auditor (G e N) e del difensore sono quelli di ab3/ab4, cambiati solo nei percorsi (hash qui sotto).
Bracci (Haiku, 8 corse ciascuno): G (porta di difesa negli auditor); N (senza porta); D = N + difensore + regole complete;
D0 = N + difensore con la sola regola della citazione letterale (come ab4).
H7 (primaria): media D − media G >= 1 difetto, permutazione unilaterale p < 0,05.
H8: difetti veri tolti dalla difesa con regole (N − D) <= 0,5 a corsa.
H9: falsi allarmi D − G <= 0,25 a corsa.
Descrittivo: D − D0; falsi tolti; cadute rifiutate per regola (a) e (b).
Falsi allarmi: rilievi non abbinati giudicati da un giudice Sonnet cieco al braccio (stesse tre classi di ab3).
Se la batteria ha meno di 15 difetti verificati dal controllore, il test si dichiara sottodimensionato.
valuta_ab5.py scritto e registrato prima della batteria
