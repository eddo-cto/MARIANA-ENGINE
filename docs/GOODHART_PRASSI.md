# La nuova prassi di taratura ha effetti Goodhart? (27 dicembre 2026)

Domanda: tarature, porte, registro e batterie introdotti oggi stanno diventando bersagli che si staccano dalla qualità
che dovrebbero misurare? Risposta breve: **sì, in sei punti misurabili**; due sono già sotto controllo, quattro no.

## Riscontri

| # | Dove | Segnale osservato | Tipo | Stato |
|---|---|---|---|---|
| 1 | Taratura del tasso di demolizioni false (tipo I) | la batteria misura giudizi sì/no su affermazioni singole, **senza passare dalle porte del core**; sui casi reali il core retrocede il 40% delle prove eseguite. Il numero citato in ogni corsa ("0% [0–7%]") non descrive il sistema che gira | la metrica certificata non è il sistema distribuito | **aperto** |
| 2 | Sicurezza comprata con potenza | 0 condanne false sui validi della batteria, ma 17 su 20 difetti veri lasciati "da leggere" dal controllo di aderenza | prudenza che migliora il tipo I peggiorando il ritrovamento | **aperto** (lotto 2E) |
| 3 | Leva dell'instradamento | sui documenti validi 3 auditor su 4 hanno chiuso rilievi dichiarando un documento mancante; il sentinella dice che senza quella dichiarazione sarebbero condanne. È la stessa leva "prudente" trovata sulle aste (1.16) | spostamento della fuga verso la leva non sorvegliata | sorvegliato (segnale ROUTING SENTINEL), non chiuso |
| 4 | Fuga "difendi tutto" | chiusa a livello di corsa (blocco "tutti reggono"); nella batteria è ricomparsa **su un singolo rilievo**: premessa sbagliata trovata e difesa dall'auditor stesso. Nessuna porta la vede | spostamento della fuga dove il controllo non guarda | **aperto** |
| 5 | Registro delle soglie | il conteggio "soglie non tarate nel percorso" è sceso da 6 a 2 oggi, ma 4 su 4 per riclassificazione (inerte, regola esplicita, politica, fuori percorso), 0 per taratura. Ogni riclassificazione è dimostrata, ma il numero è migliorato più del motore | indicatore che migliora per definizione | dichiarato qui |
| 6 | Metrica di taratura delle citazioni | sui documenti reali il "falso ancoraggio" è ~2% a ogni lunghezza: misura testo condiviso, non allucinazioni. La soglia di 30 era stata "tarata" su un indicatore non validato | indicatore indiretto scambiato per l'oggetto | dichiarato nel registro |

Due rischi di metodo, presenti per costruzione:
- **Circolarità della batteria**: genero i documenti, li controllo con lo stesso modello e giudico con lo stesso
  modello. Un'etichetta della chiave era sbagliata (V4) ed è stato un auditor a scoprirlo: il gold è in parte nostro.
- **Sentieri che si biforcano**: tra i lotti 2C e 2D una regola è fallita, è stata ridisegnata e ripresentata; la
  soglia 16 è stata scelta dopo aver visto fallire 12 sullo stesso corpus. Ogni passo è pre-registrato, ma la sequenza
  di tentativi è essa stessa una selezione sui dati. Contrappeso adottato: verifica su un corpus indipendente (corse
  reali), che ha infatti ridimensionato il risultato.

## Cosa ha funzionato contro Goodhart
- La pre-registrazione ha impedito di adottare due correzioni sbagliate (S1, S1').
- Il confronto con i dati reali ha rovesciato una conclusione presa sui dati sintetici (punto 6).
- Ogni corsa ora dice quali soglie non tarate ha usato, quindi un lettore non scambia l'assenza di avvisi per qualità.

## Contromisure proposte (non ancora adottate)
1. Tarare il tipo I **attraverso il core** (batteria fatta passare dalla pipeline completa), non sui giudizi grezzi.
2. Riportare sempre in coppia tipo I e ritrovamento: nessun numero di prudenza senza il suo costo in potenza.
3. Estendere il sentinella dell'instradamento e il segnale DEFENSE LEVER al caso "premessa trovata e difesa":
   un rilievo su una premessa (`premises`) che regge solo per difesa dell'auditor va presentato come aperto.
4. Contare a parte le soglie riclassificate e quelle tarate.
5. Ruotare la provenienza delle batterie: documenti reali anonimizzati, o generati da un altro fornitore.
