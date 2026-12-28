# ESITI stab1 — 5 corse complete di Mariana (agente Sonnet, skill, nucleo 645986b) sullo stesso pacchetto D005+D007+D009
M1: tutte e 5 le corse trovano e condannano tutti gli 8 difetti noti (8/8 ogni corsa).
M2: kappa non calcolabile: accordo totale per effetto soffitto. La stabilità NON è separabile dalla facilità dei difetti.
M3: stato di completamento identico in 5/5 (EXTERNAL_REVIEW_PENDING); governor identico (NOT_INTERNALLY_VERIFIABLE).
M4: rilievi vivi per corsa 9-12 (CV 0,11); condanne non abbinate ai difetti noti 0-2 per corsa (non giudicate).
M5: nucleo deterministico: stesso findings.json -> verdetti identici (verificato due volte).
Difetti strutturali emersi (dichiarati dagli agenti o osservati), oltre il perimetro delle misure:
1. Ruoli non ciechi in 5/5: un solo agente esegue verificatore e propagatore nello stesso contesto; la separazione è solo nel prompt.
2. deep-causal dichiarato eseguito senza sonda cieca né giudice in più corse: il registro accetta la dichiarazione.
3. source_code assegnato in modo uniforme e senza leggere la guida (es. A1·H1·Vok·R2 a tutto): la porta H9 è elusa da una dichiarazione.
4. source_grade dichiarato diverso tra corse sullo stesso materiale (1 contro 2): una leva dichiarata introduce variabilità.
5. Duplicati verificatore/propagatore non fusi (C2: 12 condanne per 8 difetti).
6. Governor: lo script governor_check.py e meta_epistemic.py calcolano la coerenza apparente in modo diverso (0,50 contro
   0,30: lo script ignora la condizione false_positives == 0); ENTRAMBI contano come difetto confermato solo accusa_vince,
   non accusa_ridimensionata, e quindi segnalano "risultato sospettosamente pulito" con 9-12 condanne ridimensionate. Bug.
7. run_core --schema scrive il marcatore .audit_pending nella cartella corrente invece che in MARIANA_OUT.
8. Fuga: le corse partivano dalla cartella del coordinatore (nome "gold_prereg"); un agente ha visto nomi di file di
   calibrazione. Nessun contenuto letto.
