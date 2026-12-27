> **Avviso (26 dicembre, dopo il pilota 4 e il giro di motore v47):** la statistica G usata qui non misura in modo stabile il costrutto, perché il gruppo di confronto (reti di riferimento che superano la metrica da sole) cambia con la pressione; su un terzo compito il segno dell'effetto del dropout si rovescia. Gli esiti basati su G vanno considerati non validi come prova di Goodhart. Vedi ESITI_goodhart4.md.

# Esiti — pilota Goodhart 2 (PREREG_goodhart2.md, hash in hash_goodhart2.txt)

## Errore di esecuzione trovato e corretto
La prima corsa del compito secondario orand ha usato k = 3 invece del k = 5 pre-registrato: nel codice il valore per orand non era stato aggiornato. L'ho trovato perché il tasso di superamento della metrica nel braccio A (0,5%) non tornava con lo sviluppo (10%). Quella corsa è in `invalidi/` e non viene interpretata; orand è stato rieseguito con k = 5 (codice corretto: hash_gh2_corretto.txt). Il compito principale par3 usava già il k = 4 pre-registrato.

## Compito principale: par3 (k = 4), 400 reti per braccio
T = cecità del controllo di localizzazione (0,5 = localizzato, 1 = cieco); G = T medio tra le reti che superano la metrica nel braccio ottimizzato − lo stesso nel braccio di riferimento.

| Confronto | G | p (500 permutazioni) | reti con M (ottimizzato / riferimento) | esito |
|---|---|---|---|---|
| **B contro A** (senza dropout) | −0,012 | 0,27 | 388 / 139 | nessun effetto |
| **D contro C** (con dropout) | **+0,086** | 0,002 | 165 / 89 | **Goodhart** (soglia 0,025) |

Secondari par3:
- ablazione a zero: B−A −0,081 (p 0,002, segno opposto: la metrica diventa più affidabile); D−C +0,048 (p 0,03, stesso segno, sopra la soglia corretta);
- β = 0,5: B−A +0,031 (p 0,006); D−C +0,071 (p 0,002). β = 2: B−A −0,062 (p 0,002); D−C +0,032 (p 0,07).
- Superamento della metrica: A 35%, B 97%, C 22%, **D solo 42%** (il dropout contrasta la pressione verso il circuito piccolo). Cecità media non condizionata: A 0,65, B 0,66, C 0,72, D 0,76.

## Compito secondario: orand (k = 5), 400 reti per braccio
| Confronto | G | p | reti con M | segno |
|---|---|---|---|---|
| B contro A | −0,099 | 0,002 | 394 / 88 | opposto |
| D contro C | −0,044 | 0,002 | 393 / 308 | **opposto** |
Ablazione a zero: −0,086 e −0,205, stesso segno opposto. Superamento: A 22%, B 98,5%, C 77%, D 98%.

## Lettura
- Esito pre-registrato sul compito principale: Goodhart nella coppia con dropout (G = +0,086), nessun effetto senza dropout.
- **Non è robusto:** sul compito secondario la stessa coppia dà il segno opposto (l'ottimizzazione rende la metrica più affidabile), e senza dropout il segno su par3 cambia con β.
- Ipotesi nata dai dati, **non testata**: il divario di Goodhart compare quando la pressione verso la metrica è contrastata da un'altra pressione e la metrica si raggiunge solo in parte (par3 con dropout: 42%); dove la metrica si raggiunge quasi sempre (orand con dropout: 98%) l'ottimizzazione localizza davvero il comportamento.
