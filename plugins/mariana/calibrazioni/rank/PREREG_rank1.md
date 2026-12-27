# PREREG rank1 — pilota del gold per il rank ancorato delle fonti (registrato prima dei dati)
Scopo: pilota, non test. Stimare (1) la distribuzione dei dati sulle classi del codice A·H·I·V di docs/RANK_FONTI.md,
(2) il tasso d'errore per classe con intervallo, (3) l'accordo tra due codificatori indipendenti (kappa di Cohen per asse),
(4) il tasso d'errore delle risposte "a memoria" del modello (classe H9). Nessuna ipotesi confermativa.
Contro l'auto-influenza:
- i fatti e la verità li sceglie un estrattore separato (Sonnet) da documenti primari ufficiali 2025-2026, senza conoscere
  la scala né lo scopo di ranking; la verità sta in /home/claude/privato/rank1, fuori dalla vista dell'oracolo;
- l'oracolo (Haiku, senza memoria della sessione) riceve solo le domande; prima risponde a memoria, poi cerca sul web e
  riporta fino a 3 fonti di domini diversi con il valore che ciascuna dà;
- due codificatori separati (Sonnet) assegnano il codice a ogni fonte usando solo le definizioni degli assi; il coordinatore
  non codifica;
- il confronto valore/verità è deterministico (numeri: stessa unità, tolleranza mezza unità dell'ultima cifra data dalla
  verità; date e numeri di articolo: uguaglianza esatta; testo: deciso da un giudice Sonnet cieco alla fonte).
Dimensione: 40 domande, fino a 120 coppie fonte-valore. Una classe con meno di 30 coppie resta "non stimata".
Esito atteso dichiarato: monotonia dell'errore lungo A e H; kappa per asse. Un asse con kappa < 0,6 va riscritto.
