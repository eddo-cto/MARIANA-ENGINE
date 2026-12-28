# Inventario delle parti non calibrate del motore (AAE 1.20.0) — base per il nuovo motore

26 dicembre 2026. Fonte: lettura del codice in `plugins/adversarial-audit-engine/aae/` e dei benchmark. Per ogni parametro: dove si trova, se cambia verdetti o segnali, e come calibrarlo nel nuovo motore.

## A. Già calibrato (ma da collegare)
| Parte | Stato | Nota |
|---|---|---|
| Tasso di demolizioni false (tipo I) | calibrato su batteria general-v3 (48 valide + 12 invalide): FDR 0 [0; 0,074], TDR 1, AUC 1, anche per `anthropic:claude-opus-5-5` (24 dicembre) | **Errore mio nei giri v40–v47:** non ho impostato `AAE_CALIBRATION`, quindi il core ha scritto "NOT CALIBRATED". La calibrazione c'era. Nel nuovo motore va collegata di default |
| Rilevazione di difetti iniettati | 14/16 difetti presenti, 2/8 difetti di assenza, 1 falso positivo su 42 controlli | riproducibile con `benchmarks/calibration/reproduce.py` |

## B. Soglie che cambiano verdetti o segnali, oggi senza taratura
| Parametro | File | Valore | Effetto | Taratura proposta |
|---|---|---|---|---|
| `DEEP_CAUSAL_MIN_FINDINGS` | layer_policy.py:27 | 5 | attiva il livello deep-causal | il codice stesso dice "ipotesi, da tarare". Curva: radici vere ritrovate dal giudice cieco al variare della soglia (2–8) su batterie con radici piantate |
| `_ALL_HELD_MIN` | gates.py:231 | 5 | blocca la chiusura se tutti i rilievi ad alta posta reggono | nullo: frequenza di "tutti reggono" su artefatti validi contro artefatti con difetti piantati, per n = 3–8 |
| `_MIN_QUOTE_CHARS` | grounding.py:28 | 12 | una citazione più corta non conta come prova | tasso di citazioni corte che ricorrono per caso nel testo (falsi ancoraggi) al variare della lunghezza |
| soglia di coerenza apparente | meta_epistemic.py:190 | ≥ 0,6, segnali da +0,5 | alza il livello di allarme del governatore | punteggi su corse con circolarità piantata contro corse indipendenti; curva ROC |
| "revisore discriminante" | meta_epistemic.py:219 | AUC ≥ 0,7 e FDR ≤ 0,2 | etichetta del revisore | da fissare con la batteria di tipo I, non a priori |
| `max_fdr` di ammissione delle negazioni | negation_spectrometry.py:59 | 0,2 | esclude revisori troppo distruttivi | idem |
| soglia di distorsione dell'aggiudicazione | adjudication_guard.py:94/140 | 0,5 | segnala distorsione da lunghezza o ordine | permutazioni su aggiudicazioni con ordine e lunghezza randomizzati: distribuzione nulla della correlazione |
| `weak_threshold` | support_geometry.py:148 | 0,6 | classifica il supporto come debole | sensibilità dell'esito tra 0,4 e 0,8 su casi etichettati |
| criteri di condanna e astensione | criterion.py:20–43 | 80 / 40, ±10 per la posta | condanna o lettura se usati | oggi esportati ma non usati nel percorso del core: tarare prima di usarli, o rimuoverli |
| validatore di rappresentatività | repr_validator.py:58–72 | z 2,0 e 3,5; punteggi 70 e 45 | segnala valori anomali | nullo su corpora senza anomalie piantate |
| peso di contraddizione | evidence_pairing.py:64 | × 1,6 | ordina i passaggi da mostrare | registro solo; verificare che non cambi i verdetti |
| etichette delle metriche di corsa | run_metrics.py:158–166 | 0,02 / 0,10 / 0,90 / 0,80 | etichette descrittive | registro solo |
| pesi del modulo di scoperta | discovery.py:53–60 | 0,30 … 0,05; spostamento massimo 0,10 | ordina opportunità, non audit | fuori dal percorso dei verdetti |
| soglie di leggibilità del fascicolo | scripts/bundle_sources.py (R4, R4.1) | parole funzionali < 3%, pronunciabili < 80% (R4.1); | lettere < 15% e cifre < 50%; quasi assente < 20 caratteri e < 4 lettere | blocca il fascicolo | messe nel vuoto tra 7 testi guasti e 22 leggibili di un solo caso: da ritarare |
| soglie D4 della proposizione | mariana/proposizione.py (P2) | Jaccard oggetto 0,3 con valore, 0,6 senza; contenimento frasi ≥ 8 caratteri | fonde duplicati | fissate a priori; S2 su 2 sole fusioni |
| attivazione deep-causal per celle | layer_policy.py:42 | ≥ 2 rilievi nella stessa cella | attiva deep-causal | stessa curva di `DEEP_CAUSAL_MIN_FINDINGS` |

## C. Limiti strutturali osservati in questa sessione
- Il giudice cieco delle cause comuni è un sotto-agente dello stesso modello: l'indipendenza è nominale (livello 1).
- La sonda di copertura segnala dimensioni "presenti ma non attaccate" quando si eredita il triage da un giro precedente: serve un controllo che il triage sia rifatto per ogni artefatto.
- Un costo `major` non riconosciuto dal vocabolario ha prodotto una sonda vuota senza errore esplicito (giro v47): serve una validazione rigida del vocabolario in ingresso.

## D. Ordine proposto nel nuovo motore
1. Collegare di default la calibrazione di tipo I esistente.
2. Validazione rigida del vocabolario e del triage.
3. Batteria con difetti e radici piantate per tarare B1, B2, B4, B5 e l'attivazione deep-causal.
4. Distribuzioni nulle per B3, B8, B11.
5. Ogni soglia tarata registra: valore, intervallo, batteria, data, identità del revisore.

| P3 importo in frase | almeno 5 cifre o decimali per estrarre l'unico importo da una frase | fissato a priori (v1.1) | `prove_tipo._IMPORTO` |
