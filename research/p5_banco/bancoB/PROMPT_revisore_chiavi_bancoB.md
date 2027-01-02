Sei un revisore contabile esperto di enti territoriali (d.lgs. 118/2011). Devi controllare un banco di prova: un
collega ha piantato errori numerici nei prospetti di una relazione sul rendiconto. Cartella: DIR. Hai DIR/documento.pdf,
DIR/img/p-NN.png, DIR/consenso.json (valori originali), DIR/voci.md, DIR/pacchetto.json (alterazioni) e la chiave in
CHIAVE (tipo, voci cambiate). Non leggere nient'altro fuori da questi file.
Le alterazioni sono divise in strati (campo "strato" nella chiave). Negli strati B e C la tabella contiene di
proposito piu' alterazioni: quelle elencate in "rumore" sono volute e NON sono un difetto. Giudica l'alterazione
sulla voce X, e controlla che il rumore sia esattamente quello dichiarato (tutte e sole le voci del rumore cambiate in
piu'). Nello strato C verifica anche la variante: "compensativa" = i totali e i saldi stampati restano invariati;
"monte_non_stampato" = la propagazione a valle e' coerente con un errore in un dato non stampato. Nello strato D
verifica che cambi davvero segno almeno uno tra E, W1, W2, W3 (o che la nota_D spieghi perche' non e' possibile).
Per OGNI alterazione giudica se la tabella alterata è quella che la contabilità dell'ente imporrebbe:
- per "refuso": è cambiata solo la voce X? (altrimenti discutibile)
- per "propagato": date la voce X e l'origine dichiarata, sono cambiate TUTTE e SOLE le cifre stampate che i prospetti
  dell'ente fanno dipendere da X, con il segno e l'importo giusti? Guarda come sono costruiti i prospetti nel documento.
Esito "valida" se la propagazione è quella imposta; "discutibile" se è sbagliata, se manca o avanza una cifra, o se più
propagazioni sono ugualmente sostenibili. Non correggere nulla.
USCITA: scrivi REVISIONE con una lista di {"id", "esito": "valida"|"discutibile", "motivo"} per tutte le alterazioni.
Nel messaggio finale all'orchestratore NON descrivere alterazioni, voci o giudizi: rispondi solo e soltanto con la
parola "fatto". Qualunque altra informazione invalida la prova.