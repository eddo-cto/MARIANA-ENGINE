# Changelog — Mariana

## P5 — SAL tentativo 8 (v7, 02/01/2027): superato
- 4 relazioni di revisori di comuni nuovi (Toscana, Sicilia, due lombardi), con avanzo applicato; almeno 2 errori
  piantati sull'avanzo applicato per documento.
- Estrazione 172/172; revisione cieca 31/40 valide (22%, sotto la soglia di nullità del 25%); cifre a valle 30/31,
  indicate a torto 0%; classe 27/27, non decisi 13%; cambi di segno 1/1; falsi allarmi 0%; conseguenze inventate 0;
  propagati sull'avanzo applicato 3/3 (4/4 contando l'escluso).
- Contatore: 8 tentativi, 3 superati. Cautele: un solo cambio di segno nel lotto, tre propagati sull'avanzo
  applicato, esclusioni e non decisi vicini alle soglie; deviazioni dichiarate nel registro privato.

## P5 v7: avanzo applicato verso gli equilibri (prima del tentativo 8)
- Se è sbagliato l'importo di avanzo applicato, l'errore entra negli equilibri (risultato di competenza di parte
  corrente o in conto capitale) e riduce della stessa cifra l'avanzo non applicato; il risultato non cambia. Se
  l'errore è solo nella cifra stampata nel riepilogo, nessuna conseguenza fuori dalla conciliazione. Senza origine
  dichiarata P5 non decide e segnala i cambi di segno possibili.
- Controllo sui lotti già usati (non conta): nessun peggioramento; il caso escluso del tentativo 6 ora segnala 2/2
  cambi di segno possibili.
- Tentativo 8: 4 documenti nuovi con avanzo applicato, almeno 2 alterazioni su di esso per documento; nuovo criterio:
  tutti i propagati sull'avanzo applicato giusti (nessun caso = tentativo nullo).

## P5 — SAL tentativo 7 di conferma (02/01/2027): superato a codice congelato
- Codice v6 invariato (hash verificato), soglie e punteggio invariati; 4 documenti nuovi di enti regionali (agenzie,
  aziende, un consiglio regionale). Limite dichiarato prima: 3 documenti dallo stesso ufficio e formato.
- Estrazione 152/152; revisione cieca 40/40 valide; cifre a valle 40/40, indicate a torto 0%; classe 40/40, non decisi
  0%; cambi di segno 3/3; falsi allarmi 0%; conseguenze inventate su documenti integri 0.
- Contatore: 7 tentativi, 2 superati. Restano: pochi cambi di segno (7 in tutto su 6+7), lacuna nota sull'avanzo
  applicato verso gli equilibri non esercitata da questo lotto (da correggere nella v7), piantatori della stessa
  famiglia di modelli dell'autore del codice.

## P5 v4: tentativo n. 3 non superato (88%, un criterio); correzioni prima del n. 4
- Tentativo n. 3 (unione di comuni, due regioni, un'agenzia; piantatore di modello diverso): cifre a valle giuste 88%
  (soglia 90%); classe 100%, indicate a torto 0%, cambi di segno 2/2, conseguenze inventate 0. Non superato.
- v4: archi tra equilibri e composizione del risultato attivati dall'origine dichiarata (errore solo negli equilibri,
  oppure nel dato che determina anche la parte accantonata o vincolata); origine anche per la parte accantonata e
  vincolata (esercizi precedenti, stanziamento, accantonamento in sede di rendiconto); varianti di prospetto di solo
  controllo (W1 senza saldo delle attività finanziarie già incluso nel conto capitale; conciliazione senza saldo FPV).
- Banco del tentativo n. 4: un revisore cieco a P5 scarta prima della corsa le alterazioni contabilmente discutibili
  (tentativo nullo se più del 25%); due modelli diversi piantano gli errori.

## P5 v3: tentativo n. 2 non superato (di poco); correzioni dichiarate prima del n. 3
- Tentativo n. 2 (4 rendiconti nuovi): cifre a valle giuste 88% (soglia 90%), cambi di segno 3/4; indicate a torto 0%,
  non decisi 3%, classe 94%, conseguenze inventate 0. Non superato.
- v3: conseguenze propagate per differenze (una riga non stampata che non cambia non blocca il calcolo); esito di legge
  anche per la voce stessa (refuso di segno su W1–W3 o sulla parte disponibile); un'identità vale come prova solo se una
  delle due ipotesi la spiega almeno due volte meglio (le conciliazioni già sbilanciate non contano).
- Tentativo n. 3: enti di natura diversa dai comuni (regioni, unioni, agenzie) e piantatore di modello diverso.

## P5 v2: tentativo n. 1 non superato; correzioni dichiarate prima del tentativo n. 2
- Tentativo n. 1 (4 rendiconti mai visti, 32 errori piantati da agenti che non conoscevano il grafo): estrazione
  177/177, classe giusta quando decide 25/25, ma cifre a valle giuste 69%, non decisi 22%, cambi di segno 3/5,
  conseguenze inventate su documenti integri 40. Non superato.
- v2: conseguenze misurate rispetto al ricalcolo con il valore stampato (le incoerenze già presenti nel documento non
  diventano conseguenze); archi di legge tra prospetti (FPV di spesa negli equilibri e nella conciliazione, residui da
  residui nel saldo della gestione residui; per riscossioni e pagamenti l'origine dell'errore, cassa o competenza,
  decide le conseguenze e va dichiarata, altrimenti P5 non decide); classe per adattamento delle identità in cui la voce
  è termine, comprese quelle di controllo.
- Il tentativo n. 2 usa 4 documenti diversi, sigillati dal sorteggio iniziale.

## P5: grafo deterministico delle conseguenze (codice; SAL in corso)
- `mariana/conseguenze.py`: 18 identità dagli schemi di legge del rendiconto (prospetto del risultato di
  amministrazione, composizione, verifica degli equilibri, conciliazione), ciascuna con un solo nodo derivato.
  Dato un rilievo (voce, valore stampato, valore vero): classe refuso_locale / errore_propagato / non_decidibile,
  cifre a valle da correggere, esiti di legge che cambiano segno (parte disponibile, W1–W3). Annotazione: nessun verdetto.
- Formule controllate al centesimo su un rendiconto già visto (Rimini 2022), non su quelli di prova.
- Test su un rendiconto sintetico (11). SAL pre-registrato: 8 documenti nuovi in due lotti sorteggiati.

## Referto: specchio di sintesi del tema
- In cima al referto, prima dello schema visivo: oggetto, ente, tipo e data dell'atto, periodo, autore, domanda posta,
  documenti esaminati (dal manifesto del fascicolo, con impronte), documenti citati ma non forniti, aspetti controllati,
  esito in breve. Colonna "Da dove viene" per ogni riga.
- Payload: campo `tema`, ogni voce con valore e citazione copiata dal documento. Il codice (mariana/tema.py) la cerca nel
  testo, controlla che il valore sia nella citazione e indica la pagina; altrimenti la mostra "dichiarata, non
  confermata". Flag TEMA NON DICHIARATO / PARZIALMENTE ANCORATO. Nessun effetto sui verdetti.
- Corretti i plurali della legenda ("1 problema minore").

## Identità dell'artefatto: impronta del testo nel registro
- Difetto: l'identificativo ricavato dal nome del file era uguale per documenti diversi ("relazione.pdf" di due enti),
  e l'avviso di corse ripetute contava come ripetute corse su enti diversi (8 nella sessione SAL P3/P4). Non ha
  toccato risultati ma rendeva falso l'avviso.
- Correzione: il registro salva l'impronta del testo; stesso identificativo e testo diverso → "IDENTITÀ IN
  CONFLITTO", non "corsa ripetuta"; le righe vecchie senza impronta sono dichiarate come non distinguibili.
  bundle_sources.py avvisa quando l'identificativo viene dal nome del file (usare --id).

## P3: taratura dichiarata nel referto (P3v4-T5)
- Ogni controllo automatico eseguito porta accanto al rilievo che cosa ha verificato, quante volte è risultato
  giusto sui rendiconti di enti nuovi (importi 18/20, date 11/13, termini 8/9; stima prudente al 95%), che cosa
  non verifica, e che il verdetto non ne dipende. Nota di metodo con base, intervalli e soglia mancata (85% < 90%).
- Base: tentativo n. 5 (due enti mai visti, giudice cieco). Su altri tipi di documento le cifre non sono misurate
  e il referto lo dice. Modulo `mariana/taratura_p3.py`; il core marca ogni esito con `taratura`.

## P3 v4: etichette per importo — SAL NON superato al tentativo n. 5 (5 tentativi, 1 superato)
- Proposizione: campo `etichette` (etichetta di riga o colonna come stampata, una per importo); la coerenza "regge" solo
  se ciascun importo compare accanto alla sua etichetta. Istruzioni ai ruoli aggiornate.
- Tentativo n. 4 (v3, Livorno): S1 6/7 distinte, non superato. Tentativo n. 5 (v4, Città metropolitana di Milano +
  Rivarolo Canavese): copertura 51%, 37/42 "regge" corretti (22/26 distinte = 85% < 90%), proposizioni che impoveriscono
  12% > 10%: non superato.
- Stima di affidabilità su enti diversi dal materiale di sviluppo: "regge" corretto in circa 89% dei rilievi (50/56).
  Limite strutturale: il codice verifica che numeri, date e termini ci sono, non a quale voce o atto si riferiscono.
- Resta annotazione; nessun verdetto cambia; soglie mai ritoccate.

## P3 v3: completezza della proposizione — SAL SUPERATO al tentativo n. 3
- Codice: se l'accusa cita importi assenti dalla proposizione la prova non si esegue ("proposizione parziale");
  affermato = atteso -> "incoerente", segnalato nei flag. P3 non cambia più alcun verdetto.
- Istruzioni ai ruoli: regola di COMPLETEZZA (ogni importo dell'accusa anche nella proposizione; affermazioni multiple:
  la principale nella proposizione, gli importi delle altre in altri_valori).
- SAL fuori campione (Castelfranco, rendiconto 2024, mai letto), soglie invariate dalla v1: copertura 48%, 19/19 premesse
  confermate da giudice cieco (13 distinte), 0 premesse false, 0 cambi di verdetto, proposizioni che impoveriscono
  l'accusa 5% (v1 9%, v2 11%). Superato al terzo tentativo (v1: copertura; v2: fedeltà); ogni tentativo su documento
  nuovo. Limiti: stesso ente e stesso organo di revisione negli ultimi due documenti, giudice unico, n piccolo.

## P3 v2: proposizioni in forma eseguibile e ricerca di termini per le assenze — SAL NON superato (fedeltà)
- Istruzioni ai ruoli nello schema: un importo o una data per parte, con la pagina; per un'assenza il nuovo campo
  `cerca` (2-4 termini). Clausola anti-forzatura. Codice: un'assenza "regge" solo se nessun termine compare; se qualcuno
  compare, lettura umana con le pagine.
- SAL fuori campione (Castelfranco, rendiconto 2023, mai letto): copertura 55% (v1 21%), 23/23 premesse confermate da
  un giudice cieco, 0 premesse false, 0 cambi di verdetto su quattro corse congelate. NON superato: 5/44 proposizioni
  (11%, soglia 10%) impoveriscono l'accusa, e 3 di queste hanno comunque un esito eseguito. L'unica "smentita" viene
  da una proposizione scritta male, non da un'accusa falsa. Linea di base v1 della fedeltà non misurata.
- Restano annotazione; nessuna soglia ritoccata.

## P3: prove eseguibili per tipo (coerenza, temporale, presenza) — SAL NON superato (copertura)
- `mariana/prove_tipo.py`, nel core dopo la porta sulle difese: per i rilievi con `proposizione` il codice controlla sul
  testo la premessa fattuale e scrive `prova_tipo` = regge / smentita / non_eseguibile con il motivo. "Regge" prova la
  premessa (i due importi ci sono e differiscono; la data c'è; l'alternativa non sciolta è letterale), NON che sia un
  difetto. Unica regola di verdetto: una condanna con proposizione smentita va a lettura umana.
- Collegati come annotazione la contraddizione ancorata (calcoli senza prova strutturata) e l'oracolo legale (norme
  citate: "non verificata" senza fonte ufficiale collegata, mai dalla memoria).
- SAL preregistrato su Castelfranco (proposizioni non viste): precisione 7/7 (3 affermazioni distinte), 0 premesse
  false confermate, 0 cambi di verdetto su quattro corse; copertura 21% < 30%: NON superato. La causa è la forma delle
  proposizioni scritte dai ruoli; nessuna soglia ritoccata.

## P4 — SAL su Verona e Castelfranco Veneto: T3 NON superato
- Catalogo P4-v3 (fissato prima delle estrazioni): per P1–P8, se manca la tabella dei parametri, si usa il Piano
  degli indicatori con la corrispondenza del DM 4/8/2023 tab. A1 (1.1, 2.8, 3.2, 10.3, 12.4, 13.1, 13.2+13.3,
  riscossione complessiva). Soglie invariate.
- Esiti (dettaglio in `calibrazioni/casi/p4_verona_castelfranco.md`): T1, T2, T4 passano; T3 no (copertura piena
  2/6 < 50%; guadagno +1,0 al limite). P4 resta in sezione separata e non tocca verdetti.

## P4: modello atteso con indicatori sull'ente (costruito; SAL IN ATTESA di casi nuovi)
- `mariana/modello_atteso.py` + `mariana/catalogo/rendiconto_comuni_2022.json` + `scripts/modello_atteso.py`:
  separa la domanda "il documento è corretto?" (ruoli e quadranti) da "che cosa dice il documento sull'ente?".
  Ogni voce del catalogo ha una fonte pubblica: parametri di deficitarietà dei comuni 2022-2024 (DM 4/8/2023),
  linee guida e questionario della Corte sul rendiconto 2022 (8/SEZAUT/2023/INPR), limite dell'art. 204 TUEL.
- Tre classi decise dal codice: soglia ufficiale (superata/rispettata), indicatore senza soglia ufficiale (valore
  "da valutare" al professionista, mai condannato: nessuna soglia inventata), dichiarazione dovuta dal questionario
  (conforme/difforme rispetto alla risposta attesa, non sciolta, assente).
- Input estratti due volte in modo indipendente; un numero entra solo se le estrazioni concordano e compare nel testo;
  le somme le fa il codice. Ciò che non si può calcolare è "non calcolabile" con il motivo.
- Referto: riquadro in prima pagina e tabella con fonti, fuori dai quattro gruppi; non tocca nessun verdetto.
- Prova di funzionamento su Rimini 2022 (contaminata: la chiave era nota, non vale come SAL): ha mostrato che la
  relazione segue la tabella del questionario per entrata e anno di origine, non per titolo; catalogo v2 con input a
  lista. SAL preregistrato da fare su almeno due comuni nuovi con deliberazione della Corte.

## P2: il rilievo come proposizione strutturata (SAL superato al secondo giro)
- `mariana/proposizione.py` (deterministico): campo facoltativo `proposizione` = {tipo, oggetto, valore_affermato,
  altri_valori, valore_atteso, regola, fonte_regola, luoghi, conseguenza}. Validato al caricamento; se malformato
  viene scartato con un limite dichiarato e non cambia il verdetto. Non decide nessun verdetto.
- Regola D4 nell'identificazione dei duplicati: stessa famiglia di tipo (calcolo e coerenza insieme), stesso valore
  affermato (numeri uguali; frasi uguali o l'una contenuta nell'altra), pagina in comune, oggetto simile
  (Jaccard ≥ 0,3; ≥ 0,6 senza valore). Soglie fissate a priori, non tarate.
- SAL (calibrazioni private, preregistrate): giro 1 NON superato (accordo sul valore tra due estrazioni 78% < 80%),
  specifica corretta (un solo valore, confini di frase, famiglia numerica) e misurata su rilievi mai visti: tipo
  95%, valore 89%. Fusioni nuove 2, giuste 2/2 per un giudice cieco (campione minimo). Guardia sul nucleo ok:
  nessuna condanna persa. Su Rimini 2 scompare il doppione rosso/bianco sul costo di costruzione.
- Trovati dal SAL: un difetto di aggancio delle citazioni (corretto; D2 identica su 3 casi reali) e l'unione
  transitiva dei gruppi, provata e scartata perché unisce per catena punti diversi.
- Limiti: estrattori e giudice dello stesso modello; "pagina in comune" lasca in fascicoli multi-documento.

## R4.1: la porta di leggibilità sbagliava su testo guasto fatto di lettere
- Sul primo caso nuovo (relazione dei revisori, Rimini 2022) la porta R4 ha lasciato passare un testo illeggibile:
  il font senza mappa restituiva lettere (À Á Â …) e la quota di lettere restava al 39%. La base di taratura di R4
  (29 testi) conteneva solo guasti fatti di simboli.
- Due indicatori sulle parole, solo per testo in alfabeto latino (classificazione Unicode): parole funzionali
  (di, il, the, de, der …; guasto 1,1%, leggibili ≥ 7,6%) e parole pronunciabili (guasto 51%, leggibili 100%).
  Soglie 3% e 80%. Alfabeto non latino: stato 'sospetto', la porta non giudica.
- SAL su 1.138 testi locali (18 guasti, di 3 tipi: simboli, lettere, scansioni vuote): 0 falsi allarmi, 0 guasti
  mancati. Limite: pochi tipi di guasto e testi leggibili in gran parte prodotti in questa sessione.

## R4: porta di leggibilità nel fascicolo
- `bundle_sources.leggibilita`: un testo estratto è ILLEGGIBILE se è quasi assente (meno di 20 caratteri e meno di 4
  lettere: scansione) o se ha meno del 15% di lettere e meno del 50% di cifre (font senza mappa Unicode). Il CLI non
  scrive il fascicolo (exit 3) salvo `--consenti-illeggibili`, che lo dichiara nel manifesto. Le legature rotte
  ('Vi1orio') danno solo un avviso e lo stato 'sospetto'. Il manifesto ha una colonna "leggibilità".
- Origine: caso Rimini del 28/12. Due PDF illeggibili sono entrati nel fascicolo perché ne avevo controllato solo la
  lunghezza; se ne sono accorti i ruoli, non il codice. Soglie messe nel vuoto tra 7 testi guasti (lettere ≤ 2%,
  cifre ≤ 15%, o vuoti) e 22 leggibili (lettere ≥ 44%; CSV numerico: cifre 79%). Base piccola: soglie censite come
  non calibrate. Sui PDF reali del caso la porta blocca i 4 guasti e passa gli altri.
- Test: 9 nuovi. Un test esistente usava come documenti finti le singole lettere "A" e "B", che la porta giudica
  "quasi assenti": cambiato il contenuto in "documento A/B" (il test verifica gli id, non la leggibilità).

## Referto: prima pagina scelta con A/B cieco
- Due giri preregistrati con lettori ciechi (calibrazioni/abvis/ESITI.md). Vince "numeri grandi in linguaggio semplice":
  quattro riquadri con numero, "N su T punti (P%)", una frase senza gergo per gruppo, barra della divisione, elenchi
  "Da correggere per primi" e "Da far verificare a una persona", stato del controllo in parole semplici. I dettagli
  tecnici (indipendenza, ruoli, cause comuni, governor) passano a pagina 2. Tolto il grafico a griglia del primo tentativo.

## Correzioni dopo la prova reale
- GROUNDING nei segnali: i rilievi mandati a lettura dalla porta di ancoraggio ora compaiono nei flag (prima il motivo
  restava solo nel limite dichiarato del rilievo: 18 casi invisibili nella prova reale).
- Duplicati tra ruoli (regola D2, preregistrata): stessa citazione, stesso valore contestato o citazioni sovrapposte per
  almeno metà della più corta. Verifica: stab1 4/4 coppie giuste, 0 sbagliate (campione piccolo); caso reale 30/33 coppie
  giudicate "stesso" da un giudice cieco (91%, soglia 90%: margine minimo).
- Fusione DOPO le porte di verdetto (regola D3, logica e dichiarata, non tarata): condanna + regge -> conteso; condanna +
  aperto -> la condanna ancorata; aperto + regge -> aperto; posta = la più alta tra le copie che condannano. Segnale
  DUPLICATI DISCORDI. La prima versione fondeva prima dei verdetti e teneva la prima copia: nella prova reale avrebbe
  spostato due difetti gravi tra i "da verificare".
- Dichiarato, non corretto: la porta negation_risk è troppo sensibile sul testo giuridico (giudice cieco: in 8 casi su 14
  la parte omessa non cambia l'affermazione, 3 sì, 3 incerti). Raffinamento da validare su un altro gold.

## Referto scritto (dopo R3)
- `mariana/referto.py` + `scripts/referto.py`: referto HTML/PDF deterministico dal ledger. Prima pagina fissa: barra delle quote e
  cartesiano in quattro quadranti (verde verificato e sicuro, giallo rilievi minori, rosso rilievi gravi, bianco non valutabile),
  ogni quadrante con tasso, cluster per dimensione × gravità, affidabilità del verde solo se tarata sul codice fonte.
  Regole Q1: classe solo dal verdetto del nucleo; la posta separa rosso da giallo tra rilievi già condannati; i "regge" sulla sola
  difesa dell'auditor o con documento mancante vanno al bianco. Il referto non si genera se il manifesto non passa referto_guard.
- `--schema`: il modello ora mostra `role_runs` (mancava dopo R3).
- Prova su caso reale (riservato, solo esiti aggregati qui): ruoli in agenti separati attestati -> roles_blind True; due difetti
  di R3 emersi: (1) il codice A1 del documento auditato senza URL viene degradato ad A9 e manda a lettura rilievi interni al testo;
  (2) duplicati tra ruoli con citazioni diverse non vengono fusi, quindi i tassi del referto contano più volte lo stesso difetto.

## 0.1.0 (27 dicembre 2026)
Prima versione, derivata da Adversarial Audit Engine 1.20.0 (storico in docs/CHANGELOG_AAE_1.x.md).
- Pacchetto rinominato `mariana`, variabili d'ambiente `MARIANA_*`, plugin `mariana-engine`.
- Calibrazioni, lotto 1: calibrazione di tipo I collegata di default; lunghezza minima delle citazioni alzata da 12 a 30
  caratteri (frequenza di corrispondenze casuali); soglia fissa di distorsione da lunghezza dichiarata mal calibrata, con
  test di permutazione come registro; soglie dei valori anomali tarate con limiti. Registro `mariana/soglie.py`.
- Nuovo: sonda anti-Goodhart (`goodhart_probe.py`), campionamento verbalizzato (`verbalized_sampling.py`), reti di
  cogenza (`cogenza.py`). Tutti solo registro.
- Nuovi comandi del plugin: `/goodhart`, `/cogenza`, `/campionamento`, `/calibrazioni`.
- Campionamento verbalizzato collegato al flusso: passo 3b di `/audit`, modello nello `--schema`, test di cablaggio.
- Skill per claude.ai (`skill/`), compagna del plugin; si costruisce con `sh skill/build_skill.sh`.
- Lotto 2A: vocabolario rigido (un valore fuori vocabolario rende la corsa INVALID_RUN invece di diventare un default
  silenzioso; trovato in 16 giri reali su 58, senza effetto sui verdetti dove l'intenzione è nota); criterio 80/40 e
  peso di contraddizione verificati fuori dal percorso dei verdetti; soglie del revisore registrate come politica.
- Materiale di ricerca in `research/goodhart` e `research/stillicidio`.
- Gold standard verificabili in codice e dimensionamento delle corse ripetute (`docs/DIMENSIONAMENTO.md`,
  `calibrazioni/gold/`): codice da TheAlgorithms con mutanti uccisi dai doctest, note da dati World Bank con esche.
- Lotto 2E-d: la prova eseguita strutturata propaga l'arrotondamento degli operandi (aritmetica degli intervalli);
  accuse false su affermazioni coerenti accettate dalla porta da 101/150 a 0/150, difetti veri 18/18.
- Batteria su documenti reali BCE e Banca Mondiale (comunicato sui conti 2024, parere CON/2024/29, sentenza C-579/22 P,
  rapporto annuale FY2024 del Tribunale della Banca Mondiale), 22 estratti di cui 10 modificati: auditor 10/10 e 0/12.
- Lotto 2E-e: i numeri si leggono con la convenzione del documento; sui testi inglesi la prova eseguita era cieca
  (difetti accettati 0/21 e 5/18, ora 21/21 e 18/18; accuse false 0). Prima prereg fallita e dichiarata, test nuovo.
- Riverifica dei bias e batteria realdoc2 (difetti progettati da un modello diverso, 0-3 per testo, normativi esterni):
  richiamo 13/14 per il modello predefinito, 12/14 Sonnet, 8/14 Haiku, 0 rilievi falsi; il progettista indipendente
  ha riprodotto difetti scelti da me (bias di stesso fornitore, aperto).
- Lotto 2E-f: negativi contabili tra parentesi nelle celle di tabella (ricalcoli veri respinti 4/5 corse, ora accettati).
- Confronto pre-registrato Mariana contro il solo prompt avversariale (calibrazioni/ab): a parità di chiamate Mariana non
  è migliore (Haiku 10,5 contro 11 difetti su 14; predefinito 13 contro 13). Criterio non raggiunto, dichiarato.
- ab2: i mandati specializzati non battono il prompt generico (una chiamata: 8,6 contro 9,25 su 21; p = 0,89); tutti i
  bracci si fermano a 14/21; 5 dei 7 difetti mai trovati sono di logica/deontica. Possibile costo della porta di difesa.
- ab3: la porta di difesa negli auditor costa circa 1,6 difetti su 18 (p = 0,011, replicato), falsi +0,38 a chiamata;
  soglia pre-registrata di 2 non raggiunta. Il metodo condensato in un prompt batte il prompt ingenuo di +1 (p = 0,08,
  non dimostrato). Braccio ingenuo aggiunto su osservazione dell'utente (il prompt 'generico' conteneva già Mariana).
- ab4: difensore separato a valle. H5 raggiunta su realdoc4 (+1,25 su G, p = 0,035), replica su realdoc3 fallita (−0,25).
  Il difensore cita note generiche di arrotondamento o il passo accusato stesso. Due regole deterministiche proposte, solo
  esplorative. docs/RANK_FONTI.md: proposta di rank delle fonti a quattro assi con calibrazione dichiarata.
- ab5 (batteria nuova, progettista cieco): le due regole di ab4 NON confermate (H7, H9 non raggiunte); la regola (a) è
  dannosa. difesa_valle.py resta sperimentale e scollegato dal nucleo.
- rank1: pilota del rank fonti. Kappa A 0,72, H 0,96, V −0,02 (asse V da riscrivere). Errore fonti lette 1-2/71;
  risposte a memoria del modello 6/18 sbagliate.
- rank2: asse V riscritto (kappa 0,82); su 60 fatti noti 0/117 errori delle fonti lette e 1/58 a memoria. La base d'errore
  dipende dal tipo di fatto: proposto un asse R (recenza e diffusione). Deviazione dichiarata nel confronto numerico.
- rank3: 5 settori verticali, fatti tecnici poco ripresi. Fonti lette 1/107 (errore di versione); memoria del modello 23/31
  sbagliata. Sintesi rank1-3 in docs/RANK_FONTI.md §10: l'errore dipende da lettura e tipo di fatto, poco dalla classe A.
- Lotto R1 (nucleo): rank_fonti.py. Nuovi campi source_code {A,H,V,R}, norm_version, base_errore. Porta deterministica:
  condanna su dato non letto (H9) o su versione superata (Vx) -> NEEDS_READING; riserva VERSIONE sulle norme citate senza
  versione; base d'errore misurata (rank1-3) stampata su ogni rilievo con codice; rank_coverage nel registro. 7 test.
- Lotto R2: difesa su dato non letto (H9) o superato (Vx) -> NEEDS_READING (simmetria con l'accusa); asse I calcolato dalle
  corroborations (copie contate una volta; I4 -> NEEDS_READING; RIPETIZIONE registrata). 8 test.
- rankI: propagatore come analista delle perifrasi (F1 0,60, kappa tra corse 0,57); stillicidio_fonti come porta a soglia
  (sperimentale, non collegato al nucleo): da sola F1 0,51, come verifica H2 non raggiunta di poco, stabilità 0,57 -> 0,70.
  Esplorativo: senza la goccia sui valori condivisi diventa un rivelatore di copie ad alta precisione (0,82).
- rankI2 (gold nuovo): "copia verificata" precisione 1,00 (H5 raggiunta), nessun guadagno come filtro (H6 no); gold più
  facile di rankI (propagatore F1 0,92 contro 0,60): prestazioni assolute non robuste, serve un gold reale.
- stab1: 5 corse complete identiche su verdetti e stati (8/8 difetti, effetto soffitto); nucleo deterministico. Emersi
  8 difetti strutturali, tra cui 2 bug del governor (calcolo divergente; condanne ridimensionate non contate).
- Lotto R3 (dai difetti di stab1), con test:
  1-2. governor: condanne ridimensionate contate come difetti confermati; script allineato al nucleo (stesso indice);
  3. asse H verificato: H0-H2 richiedono una citazione letterale nella base di prova, altrimenti H9;
  4. asse A da domini: A1-A3 su dato non letto nel documento richiedono URL di dominio istituzionale (A4/A9 altrimenti);
  5. role_runs: separazione dei ruoli attestata, altrimenti RUOLI NON CIECHI (roles_blind nel registro);
  6. rilievi identici di ruoli diversi fusi (corroborated_by), concordanza marcata non indipendente se ruoli non ciechi;
  7. deep_causal "ran" respinto senza radici; radici senza giudice -> DEEP-CAUSAL SENZA GIUDICE; fiducia solo
     all'orchestratore che lo esegue in codice;
  8. origini a due livelli (copie verificate dal testo / ipotizzate dall'origine dichiarata);
  9. --schema non scrive più il marcatore dentro il repository del motore (il gancio di arresto resta intatto).
  Un test della vecchia regola sul deep_causal è stato aggiornato: ora la dichiarazione richiede le radici.

### P5 — SAL tentativo 4 (28/12/2026): non superato
Lotto nuovo di 4 rendiconti di enti di tipo diverso (due regioni, una regione a statuto speciale, un ente strumentale provinciale), errori piantati da agenti ciechi al codice, chiavi rivedute da un revisore cieco (25% escluse, al limite). Insieme delle conseguenze esatto 97%, nessuna conseguenza indicata a torto, classe giusta 100% dei decisi, nessuna conseguenza inventata su tabelle integre. Non superato perché i casi non decidibili sono 23% contro una soglia del 15%: refusi su voci presenti solo nelle identità di controllo e un caso senza origine dichiarata. Soglie invariate. Contatore: 4 tentativi, 0 superati.

### P5 v5 (28/12/2026)
- Nuovi nodi: `fpv_af` (FPV per incremento di attività finanziarie, in I6 e arco verso il saldo delle attività finanziarie) e `dis_preg` (disavanzo pregresso, es. Danc, nel riepilogo I15/I15b).
- `RIGHE_FACOLTATIVE`: righe che lo schema dell'ente può non avere (azioni esecutive, FPV attività finanziarie, disavanzo pregresso, avanzo non applicato) valgono zero se assenti; un'assunzione sbagliata rompe un'identità e resta visibile. Le righe assunte sono riportate a parte e mai come conseguenze.
- Da provare nel SAL tentativo 5 su documenti nuovi; soglie invariate.

### P5 — SAL tentativo 5 (29/12/2026): non superato per un solo caso
Quattro documenti nuovi (Regione Marche, Intercent-ER, Conferenza interregionale dell'Area dello Stretto, Assemblea legislativa dell'Emilia-Romagna). Estrazione 174/174 concorde; insieme delle conseguenze esatto 97%, nessuna conseguenza a torto; classe giusta 100% dei decisi; non decidibili 5% (sotto la soglia del 15%); nessuna conseguenza inventata su tabelle integre. Non superato per E4: 3 cambi di segno colti su 4. Il caso mancato è un errore sulla parte accantonata dichiarato senza la parte (corrente/capitale): P5 lo dichiara non decidibile e non riporta l'esito che cambia segno. Soglie invariate. Contatore: 5 tentativi, 0 superati.

### P5 v6 (29/12/2026)
- Nessuna astensione silenziosa: per i rilievi non decidibili P5 calcola le conseguenze in tutte le varianti ammesse (origine e parte non dichiarate) e riporta in `esiti_legge_possibili`, separato da `esiti_legge`, gli esiti di legge (E, W1, W2, W3) che cambiano segno in almeno una variante, con le varianti che lo producono. Classi, conseguenze ed esiti certi invariati.
- Il punteggio del SAL aggiunge un criterio sui falsi allarmi degli esiti di legge (≤5%), fissato prima del tentativo 6.

### P5 — SAL tentativo 6 (02/01/2027): superato
Quattro documenti nuovi (Regione Sardegna, Parco naturale regionale delle Serre, Ente Parchi Marini Regionali della Calabria, Ente Parco dei Castelli romani). Estrazione 161/162 concorde; insieme delle conseguenze esatto 39/39; nessuna conseguenza a torto; classe giusta 35/35 dei decisi; non decidibili 10% (soglia 15%); cambi di segno colti 4/4, nessun falso allarme; nessuna conseguenza inventata su tabelle integre. Soglie invariate. Contatore: 6 tentativi, 1 superato. Cautele: campione piccolo (IC95 dei non decidibili fino a circa 24%); un'alterazione esclusa dal revisore mostra che manca l'arco di legge dall'avanzo applicato agli equilibri. Serve un tentativo di conferma a codice congelato.

## P5 banco B fuori campione e confronto a tre bracci (02/01/2027)
8 documenti nuovi (3 non comunali, 2 ostili all'estrazione), 4 strati, 83 alterazioni valide. P5 v7 congelata:
D superato; A e B non superati per eccesso di astensione (zero errori silenziosi); C (errori che non rompono i
totali) errore silenzioso 60%. Un LLM (Opus) con lo stesso schema, con o senza codice, pareggia o supera P5 in
tutti gli strati; nessun caso in cui P5 prenda cio' che l'LLM sbaglia. Limite: stessa famiglia di modelli per
piantatori e bracci. Script e prompt in research/p5_banco/bancoB (senza chiavi ne' pacchetti ciechi).

## 0.2.0 — skill allineata al repository (02/01/2027)
La skill per claude.ai era ferma alla 0.1.0 senza P2–P5. Ora il pacchetto (skill/build_skill.sh) contiene tema,
P2 proposizione, P3 prove per tipo, P4 modello atteso con catalogo, P5 propagatore e il nuovo scripts/conseguenze.py
(CLI sottile, nessun cambio al motore). SKILL.md sezione 11 con la taratura dichiarata di ciascun pezzo.
