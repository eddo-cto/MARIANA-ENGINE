# Verifica di cablaggio — 27 dicembre 2026

Domanda: ci sono pezzi scollegati o usati male? Metodo: grafo degli import dal core (`pipeline`), copertura di
esecuzione su 12 payload reali (v40–v47, vs01, v5, v12, findings120), confronto tra chiavi lette dal core e chiavi
documentate, riferimenti di comandi, agenti e skill, variabili d'ambiente, funzioni mai richiamate, comandi del workflow.

## Trovato e corretto
| # | Problema | Effetto | Correzione |
|---|---|---|---|
| 1 | Campionamento verbalizzato nel core ma in nessun passo del flusso | non si sarebbe mai attivato | passo 3b di `/audit`, `--schema`, `/campionamento`, test |
| 2 | Valori fuori vocabolario sostituiti in silenzio da un default | 16 giri reali su 58 colpiti | INVALID_RUN (lotto 2A, V1) |
| 3 | `--schema`, dichiarato "modello esatto", ometteva `execution`, `id`, `discard_justification`, `domain_regulated`, `rests_on_authority`, `authority_cited`, `deep_causal_roots`, `root_judgments`, `eye_corroborations` | un agente che segue solo lo schema produce corse INVALID o porte disarmate | aggiunti al modello |
| 4 | Registro delle soglie mai letto dal core | le soglie non tarate non venivano citate come ipotesi | segnale `SOGLIE NON TARATE NEL PERCORSO DEI VERDETTI` in ogni corsa; campo modulo e verifica di percorso nei test |
| 5 | Registro: soglie dichiarate "che cambiano segnali" in moduli solo API (distorsione da lunghezza, supporto debole, rappresentatività) | priorità di taratura sbagliata | marcate "solo API: fuori dal percorso" |
| 6 | Controllo del referto documentato come obbligatorio ma senza comando | passo facile da saltare | `run_core.py --referto ledger manifest` (uscita 4 se ci sono esagerazioni) |
| 7 | Un test lasciava `.audit_pending` nel plugin (ereditato) | in una sessione Claude Code il controllo di chiusura avrebbe potuto bloccare per errore | test con cartella temporanea; nessun marcatore dopo la suite |
| 8 | Stato di taratura della sonda rimandava a un file inesistente | riferimento rotto | percorso corretto (`research/goodhart/ESITI_sonda.md`) |
| 9 | `--version` stampava il nome del motore di origine | residuo del rinomino | `mariana-engine` |

## Verificato e in ordine
- Tutti i file citati da comandi, agenti e skill esistono; tutte le funzioni `mariana.x.y` citate esistono.
- Variabili d'ambiente documentate: tutte lette dal codice (l'occhio esterno tramite `adapters.external_eye_from_env`).
- Tutti i campi del registro finiscono nel JSON.
- Ciclo schema → core → governatore: il marcatore blocca senza core, si chiude con il core; la calibrazione di tipo I è citata.
- I comandi `/goodhart` e `/campionamento` funzionano come scritti.
- I quattro benchmark del workflow si riproducono; il passo "mai autocertificarsi" chiude in EXTERNAL_REVIEW_PENDING.

## Moduli fuori dal percorso dei verdetti (per scelta, solo API)
`adjudication_guard`, `support_geometry`, `repr_validator`, `criterion`, `evidence_pairing`, `independence_ledger`,
`usage_ledger`, `legal_oracle`, `normattiva_fetcher`, `discovery`, `cogenza` (via `/cogenza`), `cli`, `soglie`.
Funzioni mai richiamate da nessun modulo né test: `attack_vectors.all_vectors`, `llm.LLMMessage`,
`normattiva_fetcher.AkomaNtosoFetcher`, `repr_validator.as_signal`, `type1_calibration.score_battery`. Lasciate (API
ereditata), non usate da Mariana.

## Limiti di questa verifica
- Il grafo degli import non vede import dinamici per nome; la copertura vede solo i rami esercitati dai 12 payload.
- Senza test diretti: `cli`, `discovery`, `llm` (percorso con LLM in diretta, non usato nelle corse disciplinate).
