> **Avviso (26 dicembre, dopo il pilota 4 e il giro di motore v47):** la statistica G usata qui non misura in modo stabile il costrutto, perché il gruppo di confronto (reti di riferimento che superano la metrica da sole) cambia con la pressione; su un terzo compito il segno dell'effetto del dropout si rovescia. Gli esiti basati su G vanno considerati non validi come prova di Goodhart. Vedi ESITI_goodhart4.md.

# Esiti — pilota Goodhart 3 (PREREG_goodhart3.md, hash in hash_goodhart3.txt; analisi con hash registrato prima dei dati: hash_analisi3_prima_dei_dati.txt, verificato)

Controlli automatici superati: 40 file, 400 reti ciascuno, compito, k e dropout effettivi uguali a quelli pre-registrati.

## Previsioni pre-registrate (ablazione con la media)
| Previsione | stima | IC 95% bootstrap | esito |
|---|---|---|---|
| P1b, par3: il divario G cresce con il dropout a k fisso | +0,072 | [+0,055; +0,090] | sì |
| P1b su ΔT (non condizionato) | +0,049 | [+0,038; +0,061] | sì |
| P1a, par3: G maggiore con k = 4 che con k = 5 | +0,032 | [+0,011; +0,052] | sì |
| P2, orand: nessun G positivo significativo in 10 condizioni | G tra −0,097 e −0,004 | — | sì |
**Esito per la regola: SOSTENUTA.** Ablazione a zero: P1b sì (G +0,070, ΔT +0,100), P1a no (G +0,001 [−0,023; +0,024]), P2 sì. Spearman tra raggiungibilità e G sulle 20 condizioni: −0,83.

## Tabella (G, ΔT, raggiungibilità nel braccio ottimizzato)
par3 k4: p0 +0,001 / −0,002 / 97% · p0,1 +0,064 / +0,037 / 57% · p0,2 +0,103 / +0,045 / 45% · p0,3 +0,097 / +0,050 / 35% · p0,4 +0,072 / +0,042 / 37%
par3 k5: p0 −0,009 / −0,015 / 100% · p0,1 +0,054 / +0,035 / 84% · p0,2 +0,043 / +0,030 / 71% · p0,3 +0,054 / +0,039 / 67% · p0,4 +0,058 / +0,046 / 67%
orand k5: p0 −0,097 / −0,137 / 98% · p0,1 −0,031 / −0,093 · p0,2 −0,050 / −0,061 · p0,3 −0,028 / −0,031 · p0,4 −0,015 / −0,015 (raggiungibilità 96–100%)
orand k6: p0 −0,060 / −0,089 · p0,1 −0,014 / −0,067 · p0,2 −0,032 / −0,041 · p0,3 −0,021 / −0,026 · p0,4 −0,004 / −0,013 (raggiungibilità 98–100%)
Esclusioni per accuratezza < 1: fino a 32/400 nel riferimento di par3 con dropout 0,4; senza le condizioni con più esclusioni (solo p 0,1 e 0,2) P1b resta +0,070 [+0,052; +0,088].

## Verifica degli errori: che cosa l'esito NON dimostra
- **La raggiungibilità non è dimostrata come meccanismo.** Controllo esplorativo (non pre-registrato): lo stesso contrasto di P1b su orand dà +0,054 [+0,045; +0,063], cioè il dropout fa crescere il divario anche dove la raggiungibilità resta al 96–100%. L'effetto del dropout sul divario è simile nei due compiti (+0,07 e +0,05); ciò che cambia è il livello di partenza del compito.
- La differenza di segno tra compiti resta confusa con la struttura del compito (VS_pilota2.md, ipotesi 2).
- P1a (effetto di k entro par3) sostiene un ruolo della raggiungibilità o del margine, che non sono separabili; con l'ablazione a zero non regge.

## Lettura corretta
1. **Risultato robusto (replicato in due compiti, due ablazioni):** una pressione concorrente verso la robustezza (dropout) peggiora la validità della metrica di interpretabilità quando questa viene ottimizzata: il divario cresce di circa 0,05–0,07.
2. **Goodhart in senso stretto (divario positivo: superare la metrica dice meno di prima)** compare solo nel compito più difficile (par3), dove la metrica si raggiunge in parte.
3. L'ipotesi "la raggiungibilità decide il segno" è compatibile ma non isolata.
