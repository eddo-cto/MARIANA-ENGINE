# Quante corse servono? Dimensionamento su dati (27 dicembre 2026)

Domanda: fare 100 corse ripetute per tarare Mariana su un gold standard. Risposta dai dati: dipende da quanto le corse
concordano tra loro (correlazione intra-elemento, ICC). Campione effettivo: n_eff = n·m / (1 + (m−1)·ICC),
con n elementi e m corse.

| Dominio | ICC misurato | Conseguenza |
|---|---|---|
| Codice, gold1 (60 funzioni, 3 corse) | 0,91 (IC95 0,82–0,98) | 100 corse danno n_eff 36,5 contro 34 con 3 corse |
| Codice, gold2 (120 funzioni, 3 corse) | 0,99 (IC95 0,97–1) | le corse non aggiungono quasi nulla: servono elementi |
| Documenti a modello fisso, golddoc1 e golddoc2 | 1 (soffitto) | batterie troppo facili per gli auditor: non discriminano |
| Documenti reali (asta, 9 corse, senza gold) | ≈ 0 | ogni corsa è quasi indipendente: lì più corse servono, ma misurano rumore |

Regola adottata: 3 corse pilota per stimare l'ICC. Se il limite inferiore è ≥ 0,8 si aumentano gli elementi, non le corse,
e si fanno corse extra (~30) solo sugli elementi instabili. Se è basso, m minimo tale che n_eff raggiunga l'obiettivo.
Obiettivo sul Tipo I: limite superiore 95% ≤ 5% a zero errori richiede n_eff ≥ 59 elementi sani; ≤ 2% ne richiede ~150.

Risultati principali:
- Codice: Tipo I 0/174 su funzioni sane (tutti i falsi positivi osservati, 10 in totale, erano difetti reali negli
  originali di TheAlgorithms: errori del gold, verificati eseguendo). Potenza 60/60 per corsa su gold2.
- Le corse ripetute hanno servito soprattutto a ripulire il gold (errori di etichetta) e a trovare punti ciechi
  sistematici (un mutante mancato in 3/3 corse), non a stringere gli intervalli.
- Documenti: gli auditor hanno superato le esche (affermazioni coerenti ma diverse dal ricalcolo ingenuo), ma la porta
  deterministica 2E-c no: accettava 101/150 accuse false. Corretta con 2E-d (tolleranza propagata dagli operandi), 0/150.

Documenti reali (27/12, sera): 22 estratti da BCE e Banca Mondiale (tecnici, normativi, giurisprudenziali), 10 con
un'incongruenza inserita. Auditor: 10/10 trovate e 0/12 condanne sugli originali in 3 corse identiche (ICC 1). La porta
respingeva l'unico difetto aritmetico con migliaia all'inglese: corretta con 2E-e. Anche qui le corse ripetute non
aggiungono informazione; serve una batteria più difficile (difetti multipli, testi lunghi, errori che richiedono il diritto
esterno), non più corse.

Riverifica dei bias (realdoc2): prevalenza ignota e 0-3 difetti per testo non hanno prodotto falsi positivi; il
modello piccolo si ferma prima nei testi con più difetti; il bias residuo più serio è che progettista e auditor sono
dello stesso fornitore (il progettista indipendente ha rifatto difetti scelti da me). Le corse ripetute dello stesso
modello sono state identiche: la varianza utile viene da modelli diversi, e servirà un altro fornitore.

Limiti: auditor tutti dello stesso modello (livello 1); "corretto" nel gold di codice = supera i propri doctest;
le note a modello fisso non sono documenti reali; il gold standard di documenti reali resta da costruire.
Chiavi, file ciechi e risposte grezze sono privati; qui solo pre-registrazioni, prompt, script e aggregati
(`plugins/mariana/calibrazioni/gold/`).
