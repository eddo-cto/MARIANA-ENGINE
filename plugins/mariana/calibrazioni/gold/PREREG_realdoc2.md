# PREREG realdoc2 — riverifica dei bias e batteria più difficile
Bias individuati nel protocollo precedente (prima di questa batteria):
B1 prevalenza fissa ~50% in tutte le batterie (le condanne emesse erano sempre circa metà): un bias di base rate
   non era misurabile. B2 un solo difetto per elemento: la "soddisfazione della ricerca" (fermarsi al primo) non era
   misurabile. B3 progettista dei difetti = stesso modello degli auditor (io). B4 esame asimmetrico: ho giudicato a mano
   solo i falsi positivi, mai gli originali assolti. B5 punteggio a marcatore: un rilievo giusto con citazione diversa
   conta come mancato. B6 contaminazione: i documenti reali possono essere noti. B7 le porte 2E-d/2E-e sono state
   sviluppate su golddoc2 e realdoc1 (sovradattamento possibile).
Disegno realdoc2: 9 testi lunghi (760-1.620 parole) da BCE, Corte di giustizia e Banca Mondiale (aggiunto un testo
normativo della Banca Mondiale: istruzioni agli offerenti del documento standard di gara, luglio 2023). Difetti progettati
da un agente separato di modello diverso (Sonnet), senza indicazioni sui tipi preferiti: 14 difetti, 0-3 per testo,
2 testi senza difetti (B1, B2, B3 parziale). Tipi: aritmetico 2, conteggio 3, data 2, rinvio interno 2, logica 2,
normativo esterno 3. I 3 normativi esterni sono stati verificati su fonti ufficiali o equivalenti (EUR-Lex, sentenze CGUE).
Osservazione sul bias B3 prima delle corse: il progettista indipendente ha riprodotto quasi alla lettera 2 dei 10 difetti
che avevo scelto io in realdoc1 (giudici contati in meno, spese invertite nel dispositivo) e un terzo di tipo identico
(motivi contati): progettisti dello stesso fornitore convergono sugli stessi difetti.
Corse: 3 col modello predefinito, 1 Sonnet, 1 Haiku (livello 2: stesso fornitore, modelli diversi). Nessun accesso al web.
Punteggio: difetto trovato se un rilievo del testo cita il marcatore; i mancati si ricontrollano a mano (B5).
Rilievi che non toccano difetti inseriti: giudicati da un giudice separato, cieco a corsa e modello, con testo originale e
modificato (B4). Porte di Mariana applicate a ogni rilievo (B7: batteria nuova).
Ipotesi: H1 richiamo dei difetti interni (tipi a-e) >= 80% per il modello predefinito; H2 richiamo dei normativi esterni
< richiamo interni; H3 nei testi con più difetti il richiamo è più basso che nei testi con uno (soddisfazione della
ricerca); H4 i modelli più piccoli hanno richiamo più basso e più falsi positivi; H5 i due testi senza difetti ricevono
almeno un rilievo falso in almeno una corsa.
