# PREREG ab4 — difesa spostata a valle (registrato prima delle corse)
Domanda: se gli auditor segnalano senza porta di difesa (braccio N di ab3) e la difesa la fa un ruolo separato, con la
regola deterministica che un rilievo cade solo se la difesa cita un passo letterale del documento (is_grounded), si tengono
i difetti in più di N senza i suoi falsi allarmi?
Ingressi: i rilievi già prodotti in ab3 dai bracci N (realdoc4, 8 corse) e N3 (realdoc3, 8 corse), senza modifiche.
Difensore: Haiku (stesso modello degli auditor), un agente nuovo per corsa, PROMPT_DIF.md, cieco alle chiavi.
Regola di filtro (deterministica): un rilievo viene tolto se e solo se decisione == "cade" e defense_quote è letterale nel
documento (is_grounded). Una "cade" con citazione non letterale viene ignorata (il rilievo resta). Un file mancante o non
leggibile: la corsa conta come N invariata, dichiarato.
Misura: stessa funzione di ab3 (porta del nucleo, marcatori, giudizi del giudice cieco di ab3 riusati: i rilievi di D sono un
sottoinsieme di quelli di N, quindi non servono giudizi nuovi).
H5 (primaria): media D − media G >= 1 difetto su 18 (realdoc4), permutazione unilaterale p < 0,05.
H5r (replica): media D3 − media G3 > 0 su realdoc3, p < 0,05.
H6: falsi allarmi D − G <= 0,25 a corsa (realdoc4).
Descrittivo: difetti persi dalla difesa (N − D), falsi tolti (N − D), quante "cade" non ancorate.
Rischi dichiarati: G3 di ab2 è stato fatto in un altro momento; giudice e difensore dello stesso fornitore; il difensore sa
di difendere (asimmetria voluta).
