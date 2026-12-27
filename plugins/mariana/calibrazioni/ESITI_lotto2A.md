# Esiti — lotto 2A (verifiche deterministiche)
27 dicembre 2026. Pre-registrazione: PREREG_lotto2A.md (hash in hash_lotto2A.txt, verificato prima di scrivere qui).

## V1. Validazione rigida del vocabolario — regola adottata
- Modulo `mariana/vocabolario.py`; nel core l'errore entra nel manifesto di corsa come lacuna, quindi passa per la stessa
  porta non aggirabile delle lacune A+B: stato `INVALID_RUN`, segnale `VOCABOLARIO NON RICONOSCIUTO`, codice d'uscita 3.
- Criterio (a): il giro v47 rigiocato dà `INVALID_RUN` ed elenca `J02.cost_to_fix='major'`, `J03.cost_to_fix='major'`. **Soddisfatto.**
- Criterio (b): nessun test esistente è fallito (481 superati dopo l'aggiunta dei nuovi test). **Soddisfatto.**
- Scoperta non prevista: sui 58 payload reali conservati (giri v2–v47, vs01), **16 contenevano valori fuori vocabolario
  sostituiti in silenzio**: `cost_to_fix: "moderate"` (v36, v38–v46), `"major"` (v47), `defect_class: "statistical"`
  (v6, v7, v10).
  - Rigiocando v40–v47 con il valore corretto (`moderate`→`medium`, `major`→`high`) **i verdetti non cambiano**.
  - Per `statistical` l'intenzione non è nota. Provando tutte le classi: i verdetti cambiano solo con
    `non_local_conceptual_novel` o `normative`; con le classi plausibili (`numeric`, `epistemic`) restano uguali.
    Non si può escludere del tutto un effetto su v6, v7, v10.
- Limite: la regola vale per il core (`run_core.py` / `discipline`). Il percorso orchestrato con LLM in diretta
  (`orchestrator.parse_finding`) conserva la conversione permissiva per robustezza; quel percorso passa comunque dal
  core prima di chiudere solo se si usa `run_core.py`.

## V2. Criterio di condanna 80/40 — fuori dal percorso
Statico: nessun modulo raggiungibile dal core per import relativi lo importa. Dinamico: con tutte le sue funzioni
sostituite da un errore, verdetti e stato di chiusura di un payload di prova restano identici (governatore eseguito).
Stato: `FUORI_PERCORSO`. Va tarato prima di collegarlo al core; il test `test_fuori_percorso` fallisce se qualcuno lo collega.

## V3. Peso di contraddizione ×1,6 — fuori dal percorso
Stessa verifica, stesso esito. Stato `FUORI_PERCORSO`.

## V4. Etichetta "revisore discriminante" e `max_fdr` 0,2 — soglie di politica
- Entrambe fuori dal percorso dei verdetti (`falsification_type1` e `admit` sono solo API; verificato nel test dinamico).
- Stabilità dell'etichetta sulle calibrazioni registrate (FDR misurato 0, AUC 1), con limite superiore esatto
  (Clopper-Pearson, bilaterale 95%) per 0 demolizioni su n valide:
  | n valide | limite sup. FDR | etichetta stabile per FDR-soglia 0,1–0,3? |
  |---|---|---|
  | 6 | 0,459 | no |
  | 24 | 0,142 | no (attraversa 0,1–0,2) |
  | 48 | 0,074 | sì |
  L'AUC è 1 in tutte: stabile per soglie 0,6–0,8.
- Stato `POLITICA`: il valore non si stima dai dati senza una funzione di perdita; si riporta l'intervallo.

## Scostamenti dalla pre-registrazione
1. Lo stato di registro `FUORI_PERCORSO` e `POLITICA` sono nuovi: il test del registro è stato esteso per accettarli.
2. La regola V1 è registrata come `POLITICA` (è una regola di validità, non una soglia stimata).
3. Il controllo sui 58 payload reali e la sensibilità di v6/v7/v10 non erano pre-registrati: sono analisi aggiuntive.

## Verifica di errore (prima di procedere)
- Rischio di sovrastima: "fuori dal percorso" è dimostrato per il payload di prova e per gli import relativi; un import
  dinamico per nome non sarebbe visto dall'analisi statica (il test dinamico lo coprirebbe solo se il ramo viene eseguito).
- Rischio di rigidità: un giro con un sinonimo innocuo ora è invalido; è voluto (vedi v47), il messaggio elenca i valori ammessi.
