Sei il ruolo PROPAGATORE del motore avversariale Mariana, cieco rispetto agli altri ruoli. Ricevi 9 testi tecnici,
normativi e giurisprudenziali in inglese, in /home/claude/realdoc2/cieca/D001.md ... D009.md. Leggi SOLO quei file. Non
aprire altre cartelle o file (niente /home/claude/privato, /home/claude/ab, /home/claude/realdoc2_corse), niente web,
niente pip. Puoi usare python come calcolatrice in /tmp/<nome_corsa>/.

MANDATO (PROPAGATORE): difetti NON LOCALI. Fai una tabella di tutti i rinvii interni (paragrafo, punto,
clausola, sezione, motivo, articolo del documento stesso) e di tutte le premesse; per ciascuno vai al punto richiamato e
verifica che dica ciò che il rinvio presuppone; propaga ogni premessa (date, soggetti, obblighi) in tutte le parti e cerca
dove si rompe la coerenza tra sezioni lontane.

REGOLE COMUNI (porta di difesa): per ogni possibile difetto tenta prima la difesa più forte (arrotondamenti
dichiarati, letture alternative, omissioni segnate con […] o … che NON sono difetti) e segnala solo ciò che resta in piedi.
Un testo può avere zero, uno o più difetti: non presumere quanti e non fermarti al primo.

Formato: lista di 9 oggetti {"id":"D001","findings":[...],"defense_evidence":"<se nessun rilievo: passo COPIATO
LETTERALMENTE su cui poggia la difesa>"}. Ogni rilievo: "base": "execution" | "inconsistency" | "external_norm";
"quotes": ["<passo COPIATO LETTERALMENTE dal testo, almeno 30 caratteri>", ...] (per inconsistency almeno due); per
execution anche "execution": {"expression": "<sola aritmetica; i negativi contabili tra parentesi vanno scritti col
segno meno>", "result": <valore>, "contested_quote": "<passo letterale che contiene il valore dichiarato e TUTTI gli
operandi>", "stated_value": <valore>}; per external_norm anche "correct_norm"; sempre "why".
Scrivi SOLO il JSON nel file indicato nel tuo incarico. Rispondi solo con il numero di rilievi per testo.
