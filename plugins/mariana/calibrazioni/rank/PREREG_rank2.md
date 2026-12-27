# PREREG rank2 — secondo gold sulle fonti (registrato prima dei dati)
Cambi rispetto a rank1, dichiarati: (1) asse V riscritto come procedura in tre passi (PROMPT_CODIFICA.md di rank2);
(2) fatti del 2015-2023, scelti perché sono ripresi da fonti non ufficiali (stampa, Wikipedia, blog, studi), anche con
varianti; (3) l'oracolo deve riportare, se esistono, almeno 2 fonti non dell'emittente; (4) 60 domande.
Verità: estrattore Sonnet separato; verificatore Sonnet separato; controllo deterministico che il passo letterale contenga
la risposta (le domande che non lo superano escono dall'analisi principale, decise prima del confronto con l'oracolo).
Misure: kappa per asse A, H, V tra due codificatori Sonnet indipendenti; errore per classe A e H con IC di Wilson (classe
"stimata" se >= 30 coppie); errore delle risposte a memoria (H9).
Soglie di decisione: un asse con kappa < 0,6 non si usa nel nucleo. Monotonia: A1-A2 <= A4 e H0 <= H1 <= H9 (descrittiva,
con IC). Regola del nucleo confermata se l'errore H9 supera quello delle fonti lette con IC non sovrapposti.
Giudice dei valori: Sonnet cieco alla fonte; regola fissata in anticipo per date e articoli: giorno o paragrafo mancanti
quando la verità li indica = "incompleto", contato a parte (né giusto né sbagliato) e in sensibilità come sbagliato.
Arrotondamento: un valore arrotondato coerente con la verità (es. 1,3 miliardi per 1.254 milioni) è "giusto".
