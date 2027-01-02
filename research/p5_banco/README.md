# Banco di prova di P5 (propagatore di conseguenze)

Materiale per ripetere i SAL di P5. Qui ci sono solo prompt e script; non ci sono chiavi di taratura, pacchetti ciechi,
risposte dei revisori né esiti per alterazione, che restano fuori dal repo.

- `prompt/`: trascrizione doppia cieca dei nodi (v5), piantatore di errori (v6, origine e parte obbligatorie,
  messaggio finale solo "fatto"), revisore cieco delle chiavi, elenco delle voci.
- `script/`: confronto delle due trascrizioni (`confronta_nodi.py`), ancoraggio al documento e identità
  (`ancora.py`), corsa del motore con misura E6 (`corri_p5_v2.py`), preparazione del piantatore.
- `identificabilita/`: tetto di identificabilità di un refuso singolo sullo schema (25/48 voci localizzabili).

Flusso: documento -> due trascrittori ciechi -> consenso -> piantatore cieco al codice (modello per sorteggio) ->
revisore cieco delle chiavi -> filtro (nullo se >25% escluse) -> motore -> punteggio. Criteri ed esiti dei tentativi
nel CHANGELOG. Stato: tentativi 7, superati 2 (6 e 7, il 7 a codice congelato v6).
