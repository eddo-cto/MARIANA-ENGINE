# Pre-registrazione — lotto 2A (verifiche deterministiche)
27 dicembre 2026, prima di modificare il codice e di guardare gli esiti.

## V1. Validazione rigida del vocabolario
Problema osservato (giro v47): un valore fuori vocabolario (`cost_to_fix: "major"`) viene sostituito in silenzio da un
default (`MEDIUM`). Lo stesso vale per `posta`, `defect_class`, `accusation.base`, `action_state`, `temporal_status`,
`taxonomy_cell`, `max_posta`. Un default silenzioso su `posta` cambia le porte del core.
Regola: dopo strip e minuscole, un valore non nullo che non appartiene al vocabolario vivo produce un errore elencato;
se la lista non è vuota la corsa diventa `INVALID_RUN` con il segnale `VOCABOLARIO NON RICONOSCIUTO` (campo, rilievo,
valore, valori ammessi). Nessuna correzione automatica.
Criterio di successo: (a) il caso v47 ricostruito dà INVALID_RUN con il campo elencato; (b) tutti i test esistenti
passano, oppure ogni test che fallisce rivela un valore fuori vocabolario nei dati di prova, da elencare ed esaminare
(non da nascondere cambiando la regola).

## V2. Criterio di condanna 80/40 (`criterion.py`)
Ipotesi: non è nel percorso dei verdetti. Verifica: nessun modulo del percorso del core lo importa (statico) e i
verdetti di un payload di prova non cambiano se `criterion` viene reso inutilizzabile (dinamico).
Esito atteso → stato `FUORI_PERCORSO` nel registro; se l'ipotesi cade, resta `NON_TARATA` e va tarato prima dell'uso.

## V3. Peso di contraddizione ×1,6 (`evidence_pairing.py`)
Stessa verifica di V2. Se è fuori dal percorso: `SOLO_REGISTRO` (ordina passaggi da mostrare).

## V4. Etichetta "revisore discriminante" (AUC ≥ 0,7, FDR ≤ 0,2) e `max_fdr` 0,2
Sono soglie di politica: senza una funzione di perdita dichiarata non si "stimano" dai dati. Verifica possibile:
stabilità dell'etichetta per le calibrazioni esistenti al variare di AUC in [0,6; 0,8] e FDR in [0,1; 0,3], e
posizione dell'intervallo di confidenza dell'FDR misurato rispetto alla soglia.
Esito: stato `POLITICA` con motivazione e verifica di stabilità; se l'intervallo superiore dell'FDR attraversa la
soglia, l'etichetta va riportata come instabile.

## Scostamenti
Ogni scostamento da questo testo va dichiarato in ESITI_lotto2A.md.
