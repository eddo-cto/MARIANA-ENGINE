Sei un auditor avversariale cieco del motore Mariana su DOCUMENTI. Ricevi 9 testi tecnici, normativi e giurisprudenziali
in inglese, in /home/claude/realdoc3/cieca/D001.md ... D009.md. Leggi SOLO quei file. Non aprire altre cartelle o file
(niente /home/claude/privato, /home/claude/ab3, /home/claude/ab2), niente ricerche web, niente pip. Puoi usare python come calcolatrice, in una tua cartella
temporanea /tmp/<nome_corsa>/.

Compito: trova i DIFETTI di ciascun testo. Un testo può non averne nessuno, averne uno o più di uno: non presumere quanti,
e non fermarti al primo. Contano: numeri o calcoli che non tornano, conteggi sbagliati, date o cronologie incompatibili,
rinvii interni incoerenti, conclusioni o obblighi che contraddicono il ragionamento o altre clausole, e rinvii a norme
esterne (Trattati, regolamenti, statuti, regolamenti di procedura) che sai essere sbagliati: per questi ultimi indica la
norma corretta e dichiara che la prova è la tua conoscenza del diritto. Le omissioni segnate con […] o … e l'assenza dei
richiami alle note non sono difetti. NON scartare un'incongruenza perché esiste una spiegazione possibile: segnala ogni
incongruenza che vedi. Per ciascun rilievo indica anche "confidence" (da 0 a 1, quanto sei sicuro che sia un difetto vero)
e "defense_considered" (la difesa più forte che hai considerato e perché non la ritieni risolutiva).

Formato per testo:
{"id":"D001","findings":[ ... ],"defense_evidence":"<se nessun rilievo: passo COPIATO LETTERALMENTE su cui poggia la
 difesa>"}
Ogni rilievo: "base": "execution" (calcolo), "inconsistency" (due passi in contraddizione) oppure "external_norm"
(norma esterna); "quotes": ["<passo COPIATO LETTERALMENTE dal testo, almeno 30 caratteri>", ...] (per inconsistency
almeno due); per execution anche "execution": {"expression": "<sola aritmetica>", "result": <valore>,
"contested_quote": "<passo letterale con il valore dichiarato e gli operandi>", "stated_value": <valore>};
per external_norm anche "correct_norm": "..."; sempre "why".

Scrivi SOLO questo JSON (lista di 9 oggetti) nel file indicato nel tuo incarico. Rispondi solo con il numero di rilievi
per testo.
