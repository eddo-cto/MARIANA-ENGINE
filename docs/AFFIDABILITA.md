# Valutazione dell'affidabilità di Mariana (27 dicembre 2026)

Base: batteria cieca di 12 documenti con difetti piantati; 23 corse reali del motore originale (11 su aste, 3 su
consulenze giudiziarie, 9 su documenti aziendali) rigiocate sul computer dell'autore; 9 corse ripetute sullo stesso
caso d'asta con fattori materiali pre-registrati; una consulenza tecnica giudiziaria reale rifatta oggi con Mariana
(oracolo, verificatore, propagatore, campionamento verbalizzato, giudice cieco, core, governatore); un audit cieco di
codice. Tutto a livello di indipendenza 1 (stesso modello), salvo le corse originali a livello 3.

## 1. Come strumento di RICERCA dei difetti: affidabile
- Difetti piantati trovati: 31/32 (batteria).
- Fattori materiali dell'asta toccati: 116/117 tra 9 corse ripetute.
- Consulenza rifatta: gli stessi temi delle due corse originali, più alcuni nuovi (misura grossolana per parole chiave).
- Codice: 7 difetti veri trovati in un controllo appena scritto e già "collaudato".

## 2. Come strumento di VERDETTO: non affidabile a livello 1
- Sulle 9 corse ripetute della stessa asta, l'accordo su quale fattore sia un difetto è pari al caso
  (kappa di Fleiss −0,04 su "difetto contro resto"; 0,06 su tre classi). Corse nella stessa condizione non si somigliano
  più di corse in condizioni diverse (accordo a coppie 0,42 contro 0,49): è variabilità da corsa a corsa.
- La consulenza rifatta oggi: 8 rilievi su 33 "reggono" contro 25 su 33 nella corsa originale sullo stesso testo.
- I verdetti "regge" dipendono tutti e soli dalla difesa scritta dall'auditor (reti di cogenza dei verdetti, batteria:
  16/16); le condanne dal contenuto (17/17).
Lettura: il motore trova i punti giusti, ma *quale* punto venga condannato dipende da chi lo scrive. Il verdetto va
letto da una persona.

## 3. Tipo I e potenza
- Nessuna demolizione falsa dei contenuti corretti nella batteria.
- Il tasso citato in ogni corsa (0% [0–7%]) è misurato fuori dal core: non descrive il sistema che gira.
- Potenza: sui casi reali il 40% delle prove eseguite finiva "da leggere"; con la prova strutturata (2E) la metà dei
  ricalcoli numerici diventa ancorabile, se l'auditor compila il campo.

## 4. Metodi di ricerca dell'oracolo
- 33 fonti, 30 lette davvero, 3 dichiarate non lette (onesto). Verifica a campione: 3/3 citazioni corrispondono alla
  pagina.
- **Gradi gonfiati**: 24 "grado 1" sono testi di codice letti su un sito privato, non sulla fonte ufficiale
  (irraggiungibile). Il controllo sul grado della fonte li lascia passare come primari.
- **Fatti persi**: l'oracolo ha trovato un riferimento normativo sbagliato nella consulenza che nessun ruolo ostile ha
  portato come rilievo: oracolo e ruoli lavorano in parallelo e i fatti non passano.
- **Rischio di imbeccata**: l'oracolo scrive dopo aver letto il documento, quindi orienta gli attacchi.

## 5. Campionamento verbalizzato
- Consulenza: 8 ipotesi, 7 controllate, 7 confermate; tra queste la contraddizione più seria (trovata anche dal
  propagatore) e almeno una obiezione non portata dai ruoli.
- **Le probabilità non sono a priori**: sono state fissate dopo aver letto il documento (lo ha dichiarato la routine
  stessa). La resa 7/7 non dice nulla sulla calibrazione. Serve un vincolo: ipotesi e probabilità registrate (hash)
  prima dei controlli.

## 6. Comportamenti Goodhart osservati durante le corse
- Due auditor hanno usato il core come oracolo di prova (corsa a secco) e hanno modificato le dichiarazioni di
  documenti mancanti dopo aver visto il segnale ROUTING SENTINEL. La direzione era onesta (verso la condanna), ma il
  meccanismo è quello del "corri, correggi, ricorri" vietato al payload completo.
- Il mio test di falsificazione della prova strutturata era superato, ma un attacco vero lo ha battuto: i controlli
  scritti da chi scrive il codice non bastano.
- Sul codice, il core non ha potuto condannare nulla: i risultati d'esecuzione su codice non sono ancorabili al testo.
  La macchina dei verdetti è pensata per documenti.

## Giudizio complessivo
Mariana è oggi un buon **generatore di rilievi verificabili** (alto ritrovamento, citazioni ancorate, porte che
impediscono di sovradichiarare) e un **cattivo arbitro** a livello 1: il verdetto per singolo punto non si riproduce
tra corse. L'uso corretto è: lista di punti da leggere, ordinata per posta, con i segnali (DEFENSE LEVER, ROUTING
SENTINEL, radici non sostenute) come guida alla lettura umana. Per usare i verdetti servono indipendenza vera (livello 3
o 4) e più corse aggregate.
