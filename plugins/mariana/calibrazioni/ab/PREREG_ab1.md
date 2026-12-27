# PREREG ab1 — Mariana contro il solo prompt avversariale (pilota)
Domanda: Mariana dà un risultato migliore di un modello con un prompt avversariale? Batteria: realdoc2 (14 difetti, 9 testi).
Bracci, stesso modello e stessi strumenti (niente web):
A  un prompt avversariale (PROMPT_A = prompt di realdoc2), una chiamata.
A5 unione di 5 chiamate A indipendenti: stesso calcolo di B, controlla che il guadagno non sia solo "più chiamate".
B  Mariana: 4 ruoli ciechi (verificatore, propagatore, ragionatore, specialista normativo) + campionamento verbalizzato
   dopo i ruoli; unione; porte deterministiche di Mariana (grounding stretto, prova eseguita 2E-f, inconsistency con due
   citazioni letterali, external_norm con citazione letterale). Cinque chiamate.
Modelli: Haiku (lontano dal soffitto): A ×5 (dà A e A5), B ×2. Modello predefinito: B ×1, contro le 3 corse A già fatte
(A3 = loro unione).
Misure: richiamo (marcatore), rilievi non abbinati (giudicati da un giudice separato cieco al braccio), richiamo e
falsi DOPO le porte, costo (token dei sottoagenti).
Criterio di successo fissato ora: "Mariana migliore del prompt" solo se B batte A5 (a parità di chiamate) di almeno
2 difetti su 14 dopo le porte, senza più di 1 rilievo falso in più. B > A ma B ≈ A5 = il guadagno viene dalle chiamate
in più, non dal metodo. Pilota: n piccolo, nessuna conclusione definitiva; decide se costruire la batteria grande.
