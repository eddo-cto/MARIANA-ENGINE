# Rank di affidabilità ancorato per l'oracolo di Mariana — proposta (bozza 0.1)

Stato: proposta di disegno, NON ancora codice né calibrazione. Le cifre di partenza sono basi dichiarate tratte dalla
letteratura; vanno sostituite dalle frequenze d'errore misurate da Mariana sul proprio gold (sezione 6).

## 1. Problema
Oggi `source_grade` ha 4 valori (1 primaria depositata, 2 istituzionale, 3 generalista, 9 non dichiarata) e una sola
regola: una condanna su un dato non primario, con primaria raggiungibile, scende a NEEDS_READING. È utile ma:
- mescola tre cose diverse: chi è la fonte, quanti passaggi ci sono tra il fatto e la citazione, se il testo è la versione
  vigente;
- non dice quanto spesso sbaglia ciascun grado: il rank è ordinale, non tarato;
- conta le conferme senza verificare che siano indipendenti.

## 2. Cosa dice la letteratura (sintesi)
1. **Admiralty / NATO AJP-2.1 (ex STANAG 2511).** Due assi separati: affidabilità della fonte (A–F) e credibilità
   dell'informazione (1–6), con F e 6 = "non giudicabile". Le prove empiriche sono deboli: gli analisti confondono i due
   assi, sono poco coerenti con se stessi quando i due assi divergono, e le etichette verbali mascherano la soggettività
   invece di guidarla (Irwin e Mandel 2019; Kelly, Budescu, Dhami, Mandel 2025). Raccomandazione: criteri operativi e
   probabilità numeriche.
2. **Schum e Tecuci (credibilità della prova).** La credibilità si scompone: per la prova tangibile autenticità,
   affidabilità e accuratezza; per la testimonianza accesso e competenza, veridicità, oggettività, sensibilità
   osservativa. Più la catena di custodia.
3. **GRADE.** Si parte da un livello fissato dal tipo di prova e si scende per motivi elencati (rischio di distorsione,
   incoerenza, indirettezza, imprecisione, distorsione di pubblicazione). Lo schema è riproducibile e trasparente, anche se
   due valutatori possono arrivare a gradi diversi.
4. **IPCC (Mastrandrea 2010).** Due metriche distinte: confidenza (quantità e qualità della prova × accordo) e
   probabilità numerica con termini calibrati; ogni giudizio porta una "traccia" che spiega la base.
5. **ICD 203.** Lo standard chiede di descrivere qualità e credibilità delle fonti e di distinguere l'informazione dalle
   assunzioni dell'analista.
6. **Truth discovery (Dong, Berti-Équille, Srivastava 2009–2013).** Il voto a maggioranza fallisce quando le fonti si
   copiano: un errore si propaga per copia. L'indipendenza va stimata, non presunta.
7. **LLM e conflitti tra fonti.** I modelli seguono una gerarchia di fonti abbastanza stabile, ma la semplice
   ripetizione di un'informazione da fonte debole può ribaltarla (Schuster, Gautam, Markert 2026). Gli strumenti di
   ricerca giuridica con RAG sbagliano ancora in una risposta su sei fino a una su tre (Magesh et al. 2025).
8. **Errori di citazione.** In medicina circa il 25% delle citazioni non sostiene del tutto l'affermazione, il 12% in
   modo grave (Jergas e Baethge 2015); un sondaggio sugli autori citati dà il 16,6%. Gli articoli ritrattati continuano a
   essere citati.
9. **Lettura laterale (Wineburg e McGrew 2019).** Chi verifica i fatti per mestiere giudica una fonte uscendo da essa e
   guardando che cosa ne dicono altri, non leggendola a fondo.
10. **Logica soggettiva (Jøsang).** Fiducia come opinione (credenza, sfiducia, incertezza, base); lo sconto lungo una
    catena e la fusione di fonti hanno operatori espliciti; manca però un banco di prova per validarli.

## 3. Proposta: un codice a quattro assi, ciascuno con criteri verificabili
Ogni dato su cui poggia un rilievo porta un codice, per esempio `A1·H0·I2·V✓`.

**Asse A — autenticità e autorità dell'emittente (chi parla)**
- A1: emittente con autorità sul fatto, versione autentica (es. Gazzetta Ufficiale UE elettronica su EUR-Lex, autentica
  dal 1° luglio 2013; bilancio depositato; sentenza dal sito della corte; registro ufficiale).
- A2: emittente con autorità, versione non autentica o consolidata non ufficiale (es. testo consolidato, comunicato
  stampa sul proprio bilancio).
- A3: terzo istituzionale con dovere di accuratezza (autorità di vigilanza che cita, agenzia di rating, banca dati
  professionale).
- A4: terzo generalista (stampa, aggregatore, enciclopedia).
- A5: soggetto interessato su sé stesso (pagina dell'impresa sulle proprie qualità), fonte anonima.
- A9: non dichiarato o non verificabile.
Criterio verificabile: dominio e documento, firma o certificato dove esiste. Niente aggettivi.

**Asse H — distanza dal fatto (passaggi nella catena)**
- H0: il dato è letto nel documento che lo genera.
- H1, H2, …: numero di passaggi di citazione. Ogni passaggio porta un rischio d'errore di citazione dichiarato (base di
  partenza 12–25% per passaggio, dalla letteratura medica; da ricalibrare sul dominio).
- Un dato prodotto da un modello senza lettura del documento conta come catena di lunghezza sconosciuta: H9.

**Asse I — corroborazione indipendente (dell'informazione, separata dalla fonte)**
- I1: confermato da almeno due origini indipendenti (origine diversa, non due copie della stessa).
- I2: una sola origine, coerente con il resto.
- I3: una sola origine, in tensione con altre.
- I4: contraddetto da un'origine di grado A migliore.
- I6: non giudicabile.
Regola: due fonti che riportano lo stesso testo o lo stesso errore contano come una (contro la ripetizione).

**Asse V — validità temporale**
- V✓: versione vigente verificata (consolidato aggiornato, nessuna ritrattazione, nessuna abrogazione).
- V?: non verificata.
- V✗: superata, abrogata, ritrattata.

## 4. Regole nel nucleo (deterministiche, come le porte attuali)
1. Una condanna richiede A1 o A2 con H0 sul dato portante, se una primaria è raggiungibile (generalizza la porta di oggi).
2. Una condanna su H9 (dato da modello non letto) è sempre NEEDS_READING.
3. V? su una norma o un dato soggetto a modifica: la condanna resta, ma con la riserva "vigenza non verificata"; V✗
   ribalta la base del rilievo.
4. I4 apre un conflitto: va letta la fonte migliore, non si vota.
5. Il codice è dichiarato da chi cerca e verificato dal nucleo dove si può (dominio, presenza della citazione letterale,
   data della versione); il resto è dichiarato e marcato come tale.

## 5. Uscita tarata
Ogni dato riporta, accanto al codice, la frequenza d'errore della sua classe e la base da cui viene:
"A3·H1·I2·V? — errore atteso della classe: 15% (base: letteratura, non ancora misurata da Mariana)". Quando la classe è
misurata (sezione 6), la base diventa "misurata su n dati, intervallo …". Per i giudizi complessivi si usano termini con
intervalli numerici dichiarati (stile IPCC e Mandel): mai solo parole.

## 6. Come si ancora il rank (calibrazione)
1. Gold di affermazioni oracolari con verità nota: dati presi da documenti primari (BCE, Banca Mondiale, EUR-Lex, corti),
   poi cercati dall'oracolo nelle fonti secondarie; si confronta il valore trovato con la primaria.
2. Per ogni classe di codice si misura il tasso d'errore con intervallo; le classi con meno di circa 60 dati efficaci
   restano "base dichiarata", non "misurata" (stessa regola di dimensionamento già usata).
3. Si verifica che il rank sia monotono: se una classe "migliore" sbaglia quanto una peggiore, i due gradi si fondono.
4. Si misura l'accordo tra due assegnatori indipendenti del codice (kappa): un asse con accordo basso va riscritto con
   criteri più operativi, come suggerisce la critica all'Admiralty.
5. Pre-registrazione come per gli altri lotti.

## 7. Limiti dichiarati
- Le basi della letteratura vengono da domini diversi (medicina, intelligence, diritto USA); servono solo come partenza.
- L'indipendenza delle fonti è stimabile, non dimostrabile: il codice I1 resta una dichiarazione controllata.
- Gli assi A e I nell'Admiralty si sono rivelati difficili da tenere separati per le persone; qui la separazione è
  imposta dal codice, ma va misurata.

## Fonti principali
Irwin e Mandel (2019), Intelligence and National Security, doi 10.1080/02684527.2019.1569343 · Kelly, Budescu, Dhami,
Mandel (2025), Judgment and Decision Making, doi 10.1017/jdm.2025.10007 · Tecuci, Schum, Marcu, Boicu (2016),
Intelligence Analysis as Discovery of Evidence, Hypotheses, and Arguments, Cambridge · GRADE, Cochrane Handbook cap. 14 ·
Mastrandrea et al. (2011), Climatic Change 108:675–691 · ODNI, ICD 203 · Dong, Berti-Équille, Srivastava (2009),
PVLDB 2(1) · Schuster, Gautam, Markert (2026), arXiv 2601.03746 · Magesh et al. (2025), J. Empirical Legal Studies
22:216 · Jergas e Baethge (2015), PeerJ 3:e1364 · Wineburg e McGrew (2019), Teachers College Record · Jøsang,
Subjective Logic · Reg. (UE) 216/2013 e 2024/741.

## 8. Pilota rank1 (esiti, calibrazioni/rank/)
- Accordo tra due codificatori: A kappa 0,72; H kappa 0,96; V kappa −0,02. L'asse V va riscritto con un criterio operativo
  (data della pagina contro data dell'ultima revisione pubblicata dall'emittente), poi rimisurato.
- Fonti trovate e lette: 1 errore vero su 71 coppie (forse 2); A4 (stampa, aggregatori) 2/34, A1-A2 0/35.
- Risposte del modello a memoria (H9): 6 sbagliate su 18 (33%, IC 16-56%). È la classe più rischiosa misurata finora:
  conferma la regola 2 della sezione 4 (un dato da modello non letto è sempre NEEDS_READING).
- Le classi A3, A5, H2 hanno troppo pochi casi: il prossimo gold deve scegliere domande per cui esistono fonti deboli.

## 9. rank2 (esiti, calibrazioni/rank/)
- Asse V riscritto come procedura: kappa da −0,02 a 0,82 (con la riserva che la procedura non è stata applicata per intero).
  Kappa A 0,86, H 0,63: i tre assi superano la soglia di 0,6.
- Su 60 fatti noti 2015-2023: 0 errori veri su 117 fonti lette (stampa e aggregatori compresi), 1 su 58 a memoria.
- Conseguenza per il disegno: la base d'errore va condizionata al TIPO DI FATTO oltre che alla fonte. Proposta di un quinto
  asse, R (recenza e diffusione): R1 fatto anteriore al limite di conoscenza del modello e molto ripreso; R2 anteriore e poco
  ripreso; R3 posteriore al limite. Basi misurate finora: memoria R1 circa 2% (rank2), memoria R3 circa 33% (rank1).
- Classi delle fonti: con 0-2 errori si hanno solo limiti superiori (A4 sotto l'11% sui fatti noti). Per misurare A3-A5 su
  fatti difficili serve un gold con fatti recenti o contesi.

## 10. rank3 e sintesi dei tre gold (calibrazioni/rank/)
rank3: 60 fatti tecnici poco ripresi in 5 settori (lavoro e CCNL, fisco, catasto e aste, regolazione finanziaria UE,
fiere e turismo). Kappa A 0,93, H 1,00, V 0,61.

| Classe misurata | rank1 (recenti) | rank2 (noti) | rank3 (tecnici, poco ripresi) |
|---|---|---|---|
| Fonti lette, tutte le classi | ~1/71 | 0/117 | 1/107 (errore di versione) |
| Risposta a memoria del modello | 6/18 (33%) | 1/58 (2%) | 23/31 (74%) |

Conseguenze per il nucleo:
1. La base d'errore dipende soprattutto da DUE fattori: se il dato è stato letto (H0-H1 contro H9) e il tipo di fatto (asse R).
   La classe A della fonte, sui fatti misurati, sposta poco (limiti superiori 12-26%, errori osservati quasi nulli).
2. Basi dichiarate, misurate da Mariana: H9·R1 circa 2% (IC 0,3-9%); H9·R2 circa 74% (IC 57-86%); H9·R3 circa 33% (IC 16-56%);
   dato letto, qualsiasi A: circa 1% (IC sotto il 5%).
3. L'unico errore vero delle fonti lette in rank3 è di VERSIONE (testo consolidato al posto dell'originale): l'asse V va
   tenuto, e per i testi normativi la domanda deve sempre dichiarare la versione.
4. Confidenza dichiarata a memoria in rank3: media 0,31 sulle risposte sbagliate (24) contro 0,46 sulle giuste (8). Segnale
   debole e sovrapposto: da registrare, non da usare come filtro.

## 11. Nel nucleo (lotto R1) e limiti
Implementato in mariana/rank_fonti.py. Limiti: le basi di memoria sono misurate su Haiku come oracolo e valgono per quel
modello; un altro modello va rimisurato.
Lotto R2: la porta copre anche la difesa (un rilievo che regge su un dato H9 o Vx scende a NEEDS_READING) e calcola l'asse I
dalle corroborazioni dichiarate (copie = una origine; I4 contraddizione da fonte migliore -> NEEDS_READING). Limite: le
origini sono dichiarate da chi cerca; il nucleo riconosce come copia solo la stessa origine o lo stesso testo normalizzato,
non una parafrasi della stessa fonte. Le soglie I non sono ancora calibrate su un gold.
