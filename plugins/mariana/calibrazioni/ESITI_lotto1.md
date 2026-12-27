# Mariana — esiti delle calibrazioni, lotto 1 (PREREG_lotto1.md, hash in hash_lotto1.txt)

## C1 — Calibrazione di tipo I collegata di default: FATTO
Se la variabile d'ambiente manca, il core usa `benchmarks/type1_calibration/_calibration.jsonl`. Test nuovo: l'identità `anthropic:claude-opus-5-5` riceve la citazione della batteria general-v3 (FDR 0, intervallo 0–7,4%); un'identità sconosciuta riceve ancora "NOT CALIBRATED".
Nota d'uso: il core cerca la calibrazione per `internal_identity` del payload (predefinito `anthropic:internal`, che non è calibrato). Va impostato nel payload.

## C2 — Lunghezza minima di una citazione: SOGLIA ALZATA da 12 a 30
Frequenza con cui un frammento preso da un documento **diverso** compare per caso nella fonte (limite superiore al 95%):
| L (caratteri) | 8 | 10 | 12 | 16 | 20 | 25 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|
| inglese–inglese | 30% | 15% | **8,8%** | 2,9% | 1,2% | 0,7% | 0,6% | 0,4% |
| italiano–italiano | 26% | 17% | **11,8%** | 5,5% | 3,5% | 1,5% | 0,9% | 0,1% |
| lingue diverse | 1,6% | 0,3% | 0,1% | 0,1% | 0,1% | 0,1% | 0,1% | 0,1% |
Con 12 caratteri, una frase che non viene dalla fonte vi compare per caso circa una volta su dieci se i documenti parlano dello stesso argomento. Il minimo L con limite ≤ 1% in tutte le coppie è 30.
- **Costo:** tra le 395 citazioni dei giri di motore di questo progetto, il 15,9% è più corta di 30 caratteri e d'ora in poi andrebbe in lettura.
- Il segnale di rischio da negazione (che non accetta prove) mantiene 12 come soglia separata, non tarata.
- Quattro test che usavano citazioni corte sono stati aggiornati con citazioni più lunghe, mantenendo lo stesso scopo; tutti i 457 test passano; il benchmark dei difetti iniettati si riproduce.
- **Limiti:** corpus piccolo (3 documenti inglesi, 2 italiani, dello stesso autore, quindi con frasi in comune). La soglia minima di lunghezza dei documenti (20.000 e 8.000 caratteri) l'ho scelta al momento dell'esecuzione: scostamento dalla pre-registrazione, dichiarato. Un corpus più ampio e indipendente potrebbe abbassare la soglia.

## C3 — Distorsione da lunghezza: SOGLIA FISSA MAL CALIBRATA, SOSTITUZIONE NON ADOTTATA per la regola
Falsi allarmi senza alcuna distorsione (quota di SÌ 0,2 / 0,5):
| n | 8 | 12 | 20 | 40 | 100 |
|---|---|---|---|---|---|
| soglia fissa \|r\| ≥ 0,5 | 15,5% / 17,8% | 8,5% / 8,1% | 3,0% / 2,3% | 0,2% / 0,1% | 0% / 0% |
| permutazione p < 0,05 | **1,8%** / 3,3% | 3,0% / 4,6% | 5,0% / 5,1% | 5,5% / 5,2% | 5,3% / 4,8% |
Potenza con distorsione forte (pendenza 1), n = 100: soglia fissa 5–9%, permutazione 95–98%.
- La soglia fissa sbaglia in due modi: troppi falsi allarmi con pochi candidati, nessuna potenza con molti.
- La regola di permutazione è ben calibrata, ma con n = 8 e quota di SÌ 0,2 scende all'1,8%, sotto il limite pre-registrato del 2%: per la regola **non** sostituisce la soglia fissa. È disponibile come registro (`length_bias_permutation`). Il limite inferiore era pensato contro una regola inutile; una regola prudente con pochi dati non è un difetto. Proposta: correggere il criterio nel lotto 2 e adottarla.
- Scostamento dichiarato: per il costo di calcolo il p di ogni ripetizione è stimato con 400 permutazioni (n ≤ 20) o 200 (n > 20), non 2000.

## C4 — Valori anomali: 3,5 TENUTA CON LIMITI, 2,0 SOLO DA LEGGERE
Falsi allarmi per elemento, soglia 3,5 (soglia 2,0):
| n | normale | t con 3 gradi | log-normale |
|---|---|---|---|
| 10 | 1,5% (8,4%) | 4,4% (12,7%) | 8,9% (15,7%) |
| 30 | 0,36% (6,1%) | 3,3% (11,5%) | 8,2% (15,5%) |
| 100 | 0,11% (5,1%) | 3,0% (11,0%) | 8,0% (15,5%) |
- 3,5 rispetta il criterio (≤ 1% per elemento su dati normali) solo da 30 valori in su; con code pesanti o dati asimmetrici dà il 3–9% di falsi allarmi per elemento. Registrata come tarata con limiti.
- 2,0 dà il 5–16% di falsi allarmi: è una segnalazione da leggere, non una prova.

## Verifica degli errori e campionamento verbalizzato sul lotto
| Possibile errore | prob. | stato |
|---|---|---|
| C2 sovrastima la frequenza casuale perché i documenti dello stesso autore condividono frasi vere | 0,5 | possibile; dichiarato; serve un corpus indipendente |
| C2 sottostima, perché una citazione inventata da un modello imita lo stile della fonte più di un documento diverso | 0,3 | non misurato; servirebbero citazioni inventate da un modello |
| C3 scelta delle lunghezze log-normali non rappresentativa | 0,2 | la permutazione è indipendente dalla distribuzione; la soglia fissa no |
| C4 i dati reali del motore non sono normali | alta | per questo il limite "n ≥ 30, dati simmetrici" |
| Il registro delle soglie va fuori sincronia con il codice | 0,3 | test che confronta i valori del registro con il codice |

## Che cosa resta (lotto 2: serve un revisore che giudichi batterie costruite apposta)
Attivazione deep-causal (5 rilievi), blocco "tutti reggono" (5), coerenza apparente (0,6), revisore discriminante (AUC 0,7 e FDR 0,2), ammissione delle negazioni (0,2), geometria del supporto (0,6), criterio di condanna (non usato), e la correzione del criterio di C3.
