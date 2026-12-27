# ESITI ab5 — conferma delle regole di difesa su batteria nuova (realdoc5, 21 difetti, progettista cieco)
Difetti trovati per corsa (Haiku) e falsi allarmi a corsa (giudice Sonnet cieco):
G (porta negli auditor): media 11,25; falsi 0,12.  N (senza porta): 12,00; falsi 1,62.
D (N + difensore + regole complete): 12,00; falsi 1,62.  D0 (N + difensore, solo citazione letterale): 12,00; falsi 0,50.
H7 (D − G >= 1, p < 0,05): +0,75, p = 0,30. NON raggiunta. Sensibilità senza i 2 difetti dubbi: +0,25, p = 0,45.
H8 (difetti veri tolti dalla difesa <= 0,5): 0. Raggiunta, ma il difensore qui non ha tolto difetti veri neanche senza regole.
H9 (falsi D − G <= 0,25): +1,50. NON raggiunta.
Regola (a) "la difesa non può citare il passo accusato": ha rifiutato 11 cadute, e così ha impedito al difensore di togliere
falsi allarmi veri (D0 0,50 contro D 1,62): quando l'auditor cita lui stesso il passo che lo smentisce, la regola protegge il
falso allarme. Regola (b) sull'arrotondamento: mai attivata.
Conclusione: le due regole esplorative di ab4 NON sono confermate; la (a) è dannosa in questa batteria. Non vanno adottate
nel nucleo. Il vantaggio di togliere la porta dagli auditor (N − G) è +1,62 / +1,75 / +0,75 su tre batterie, con costo in
falsi allarmi 0,38 / 0,13 / 1,50: il saldo dipende dalla batteria. Il compromesso migliore osservato qui è D0.
Limiti: 8 corse per braccio; controllore non cieco; un'incongruenza già presente in un originale ha generato 6 rilievi gemelli
giudicati falsi allarmi (caso discutibile secondo il giudice stesso: con criterio più severo i falsi di N scendono).
