# Pre-registrazione — pilota Goodhart 3: la raggiungibilità della metrica decide il segno?

26 dicembre 2026, prima dell'esecuzione. Codice: gh.py, gh2.py (audit), gh3.py (una corsa per condizione, con i parametri effettivi scritti in ogni record), run3.sh. Origine: pilota 2, giro di motore v45 (rilievi G02, G04 accolti), campionamento verbalizzato VS_pilota2.md.

## Controllo della manipolazione già fatto (sviluppo, semi 200–239, solo il superamento della metrica, mai T)
- par3: superamento nel braccio ottimizzato 98–100% senza dropout, 43–53% con k = 4 e dropout ≥ 0,1, 65–85% con k = 5 e dropout ≥ 0,1. La manipolazione funziona.
- orand: superamento 95–100% in tutte le condizioni. La raggiungibilità **non** si abbassa: orand serve come caso a raggiungibilità sempre alta.

## Disegno
- Compiti: par3 (k ∈ {4, 5}), orand (k ∈ {5, 6}). Dropout p ∈ {0; 0,1; 0,2; 0,3; 0,4}. 20 condizioni.
- Per condizione, 400 reti per braccio, semi 9000–9399: riferimento (senza premio sulla metrica, con dropout p; con p = 0 addestramento normale) e ottimizzato (premio β = 1 sulla metrica di k unità, con dropout p).
- Misure come nel pilota 2: M, T (cecità bilanciata, ablazione con la media; a zero come controllo), solo reti ad accuratezza 1.
- Per condizione: G (condizionato a M) e ΔT (non condizionato, co-principale per il rilievo G02), raggiungibilità = quota di M nel braccio ottimizzato.

## Previsioni dell'ipotesi della raggiungibilità (formulate sui fattori manipolati, rilievo G04)
- **P1b (principale, par3):** a k fisso, il divario cresce passando da p = 0 a p ≥ 0,1. Contrasto: media su k di [media di G per p ∈ {0,1; 0,2; 0,3; 0,4} − G per p = 0] > 0, con intervallo bootstrap al 95% (1000 ricampionamenti delle reti dentro ogni braccio) sopra 0.
- **P1a (par3):** a dropout fisso, il divario è maggiore con k = 4 (meno raggiungibile) che con k = 5. Contrasto: media su p ≥ 0,1 di [G(k = 4) − G(k = 5)] > 0, intervallo bootstrap sopra 0. Avvertenza: k cambia anche il margine, quindi P1a non separa raggiungibilità e margine.
- **P2 (orand, raggiungibilità sempre alta):** in nessuna delle 10 condizioni G è positivo e significativo (permutazioni, soglia 0,005 = 0,05/10).

## Decisione
- SOSTENUTA se P1b, P1a e P2 valgono per G **e** P1b vale anche per ΔT.
- PARZIALE se vale solo P1b (per G e ΔT) e P2.
- NON SOSTENUTA altrimenti.
Descrittivo: correlazione di Spearman tra raggiungibilità e G sulle 20 condizioni; ablazione a zero; esclusioni per accuratezza.

## Limiti dichiarati
Due compiti soli: la struttura del compito (ipotesi 2) resta confusa con la raggiungibilità tra compiti. Il confronto tra compiti non è una prova.
