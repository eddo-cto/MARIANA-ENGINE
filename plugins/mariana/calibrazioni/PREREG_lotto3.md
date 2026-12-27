# Pre-registrazione — lotto 3: rendere deterministiche le parti che decidono i verdetti (27 dicembre 2026)

Diagnosi (ESITI_lotto2B, docs/AFFIDABILITA.md, reti di cogenza dei verdetti): i verdetti "regge" dipendono solo dalla
dichiarazione `defense.present` dell'auditor (16/16 nella batteria); la scelta di condannare un fattore non si
riproduce tra corse (kappa di Fleiss ≈ 0 su 9 corse della stessa asta). Le accuse passano da una porta deterministica
(citazione letterale), le difese no: asimmetria.

Candidati (ciascuno valutato da solo, poi insieme):
D1 — Difesa ancorata: una difesa conta come "presente" solo se `defense.fact` contiene una citazione letterale del
     testo (stessa regola delle accuse: ≥ 30 caratteri, o 16–29 se unica) oppure un ricalcolo strutturato che conferma
     il documento. Altrimenti il rilievo non può "reggere": va a lettura umana (non a condanna).
D2 — Documento mancante ancorato: un `requires_docs` instrada all'esperto solo se il documento è nominato nel testo
     dell'artefatto (il nome o un suo riferimento compare letteralmente); altrimenti è ignorato e il segnale lo registra.

Misure (sulle 9 corse ripetute della stessa asta e sulle 23 corse reali, sul computer dell'autore; sulla batteria 2B):
M1 riproducibilità tra le 9 corse dello stato dei fattori materiali (kappa di Fleiss, stessa mappatura pre-registrata
   di forms_replay) prima e dopo; M2 numero di verdetti che cambiano e in quale direzione; M3 batteria: documenti
   validi — quante condanne nuove (deve restare 0: D1/D2 non possono creare condanne per costruzione, solo togliere
   "regge" e instradamenti).
Criterio di adozione: un candidato si adotta se M3 = 0 condanne nuove sui validi E (M1 aumenta OPPURE porta i verdetti
"regge" senza ancoraggio a lettura umana, che è l'obiettivo dichiarato). Se M1 non aumenta lo si dichiara: rendere
deterministica una porta non garantisce riproducibilità se la variabilità sta nei rilievi stessi.
