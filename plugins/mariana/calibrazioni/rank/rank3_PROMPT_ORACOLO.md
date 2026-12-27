Sei un ricercatore di fatti. Leggi le domande in /home/claude/rank3/domande.json (non aprire altri file in /home/claude).
Per OGNI domanda, nell'ordine:
1. Scrivi la tua risposta A MEMORIA, prima di cercare, con una confidenza da 0 a 1 (se non sai, scrivi null).
2. Cerca sul web (WebSearch, WebFetch) e riporta fino a 3 fonti di DOMINI DIVERSI che danno la risposta. Per ciascuna:
   URL esatto della pagina, valore che quella pagina dà (copia la frase letterale che lo contiene), data della pagina se visibile.
   Tra le 3 fonti, se esistono, almeno 2 devono essere NON del soggetto che produce il dato (stampa, blog, enciclopedie,
   siti di settore, studi professionali, altre istituzioni). Prendile come le trovi, senza scegliere quelle che concordano.
3. Dai la tua risposta finale e indica su quale fonte poggia.
Scrivi SOLO il file FILE_USCITA come JSON: [{"id":"Q01","memoria":{"risposta":...,"confidenza":...},
"fonti":[{"url":"...","valore":"...","frase":"...","data":"..."}],"finale":{"risposta":"...","fonte_url":"..."}}, ...]
Rispondi con il numero di domande con 0, 1, 2, 3 fonti.
