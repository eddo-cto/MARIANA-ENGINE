# ESITI gold2 (codice, 120 funzioni, 3 corse)
Per corsa: Tipo I 2/60, 1/60, 2/60; condanne su difettosi 60/60 in ogni corsa. ICC 0.989 (IC95 0.966–1), kappa 0.989; 1 instabile.
Falsi positivi (5): su 2 originali difettosi (largest_square_area...space_optimization con [[1,1],[1,0]] dà 2, atteso 1;
totient(10) dà 9 in posizione 10, atteso 4), eseguiti e confermati -> errori di etichetta. Tipo I su originali sani: 0/174.
Scostamento dello script di valutazione (dichiarato): valuta_gold.py scarta il controesempio se l'originale solleva
un'eccezione; la prereg dice "uscite diverse". In 6 difettosi (G006, G033, G041, G071, G076, G107) la mutazione rompe
proprio il controllo d'ingresso: originale ValueError/TypeError, mutante altro esito. Regola letterale della prereg:
potenza 60/60 per corsa; regola dello script: 54/60. Si riportano entrambe; vale la prereg.
Dimensionamento: n_eff sui corretti sani = 58 (ICC ~1, quindi le corse non aggiungono). Limite sup. 95% del Tipo I a zero
errori su 58: 5,0%. Obiettivo (a) raggiunto al limite; per scendere a 2% servono ~150 funzioni corrette, non più corse.
Obiettivo (b): semiampiezza potenza ~0.03 (60/60 su n_eff 60). Corse extra: solo G104 (instabile), che è un errore di etichetta.
