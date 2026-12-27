# PREREG rank3 — fatti poco ripresi in settori verticali (registrato prima dei dati)
Scopo: misurare l'errore per classe di fonte dove le fonti dovrebbero divergere (classe R2: fatto anteriore al 2025, poco
ripreso o conteso), e l'errore per settore.
Settori (12 domande ciascuno): S1 lavoro e CCNL italiani; S2 fisco italiano; S3 catasto, immobili e aste; S4 regolazione
finanziaria UE e vigilanza bancaria; S5 fiere, eventi e turismo (Italia/UE).
Fonti primarie ammesse: Gazzetta Ufficiale, Normattiva, Agenzia delle Entrate, INPS, Ministero del Lavoro, CNEL (archivio
CCNL), ISTAT, Agenzia Entrate OMI, Banca d'Italia, BCE, EBA, EUR-Lex, CGUE, Cassazione, ENIT, Eurostat.
Correzione del confronto numerico, fatta prima dei dati e provata sui casi noti di rank1-rank2: conversione delle unità
(milioni/miliardi) e accettazione di un valore arrotondato coerente con la verità (regola già registrata in rank2).
Il resto come rank2: estrattore, verificatore, controllo deterministico dei passi, oracolo (Haiku, 6 corse), due codificatori,
giudice cieco con la classe "incompleto".
Misure: kappa per asse; errore per classe A e H e per settore con IC di Wilson; errore della memoria (classe R2).
Ipotesi descrittive registrate: (1) errore A4 > errore A1-A2 con IC non sovrapposti; (2) errore della memoria R2 tra quello
di R1 (rank2, circa 2%) e quello di R3 (rank1, circa 33%). Nessuna soglia di decisione oltre al kappa >= 0,6 per asse.
