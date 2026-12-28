# PREREG rankI — il propagatore come analista delle perifrasi; lo stillicidio come porta a soglia (prima dei dati)
Domande: (1) un ruolo LLM (propagatore) riconosce l'origine comune delle fonti meglio della regola attuale del nucleo
(stessa origine dichiarata o stesso testo normalizzato)? (2) la porta a soglia stillicidio_fonti (pesi e soglia congelati,
hash qui sotto) usata come VERIFICA delle dichiarazioni del propagatore ne migliora la precisione senza perdere troppo
richiamo? (3) le corse ripetute del propagatore sono stabili, e la porta le rende più stabili?
Gold: 12 insiemi di 6-9 brani ciascuno, generati da un agente Sonnet separato che conosce solo la genealogia da simulare
(origini indipendenti, copie, traduzioni, riassunti, arrotondamenti, errori ereditati, aggregatori), non la porta né i
suoi indizi. Genealogia vera in privato. Un controllore Sonnet separato verifica che i brani siano coerenti con la genealogia.
Bracci: B (regola attuale: testo normalizzato identico), S (stillicidio_fonti.origini, TAU=3), P (propagatore, Haiku,
8 corse ripetute indipendenti), P+S (coppie dichiarate da P accettate solo se la somma delle gocce >= 2; soglia di verifica
fissata qui, diversa da quella di scoperta TAU=3, e non ritoccabile).
Misure: precisione, richiamo e F1 sulle coppie "stessa origine" rispetto alla genealogia vera, per insieme e in media;
intervalli bootstrap sugli insiemi (2000 ricampionamenti); stabilità tra le 8 corse: kappa di Fleiss sulle etichette di coppia.
H1: F1(P) − F1(B) >= 0,15, IC95 bootstrap sopra 0.
H2: precisione(P+S) − precisione(P) >= 0,05 e richiamo(P) − richiamo(P+S) <= 0,10.
H3 (descrittiva): kappa di Fleiss di P+S >= kappa di P.
H4 (descrittiva): F1 di S contro P.
Rischio dichiarato prima dei dati: la goccia g1 premia anche valori veri condivisi (indizio debole in letteratura): può
fondere origini indipendenti corrette. Misurato a parte: falsi "stessa origine" di S tra origini indipendenti concordi.
Arresto: un solo giro; nessuna ritaratura di pesi o soglie sul gold.
