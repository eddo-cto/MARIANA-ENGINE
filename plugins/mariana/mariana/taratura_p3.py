"""Taratura dichiarata delle prove per tipo (P3 v4).

Base: tentativo n. 5 del SAL P3, unico eseguito con il codice v4 su documenti mai visti.
Due enti diversi dal materiale di sviluppo (una città metropolitana, un comune piccolo), rendiconto 2024,
giudizio cieco per ogni esito. Soglie e criteri pre-registrati; il SAL NON è stato superato (S1 85% < 90%
sulle affermazioni distinte, S5c 12% > 10%), perciò P3 resta un'annotazione e non cambia nessun verdetto.
Qui si dichiara quanto vale, non che "funziona".

Un esito "regge" conta come giusto solo se il giudice cieco ha trovato la premessa vera E riferita
all'oggetto dell'accusa. Intervalli: Wilson al 95%.
Solo aggregati: nessun dato degli enti, nessun testo delle relazioni.
"""

TARATURA_ID = "P3v4-T5"
BASE = "42 esiti 'regge' su 2 enti mai visti (rendiconto 2024), ciascuno controllato da un giudice cieco"

# tipo -> (giusti, totale, limite basso IC95, limite alto IC95)
REGGE = {
    "tutti":     (37, 42, 0.75, 0.95),
    "coerenza":  (18, 20, 0.70, 0.97),
    "temporale": (11, 13, 0.58, 0.96),
    "presenza":  (8, 9, 0.56, 0.98),
}
INCOERENTE = (3, 3)   # accuse giudicate infondate su 3 segnalate: base troppo piccola per una percentuale

COSA_VERIFICA = {
    "coerenza": "i due importi citati sono stampati nel documento, ciascuno accanto all'etichetta indicata",
    "temporale": "le date citate sono stampate nel documento",
    "presenza": "i termini cercati compaiono, o mancano, nelle pagine indicate",
}
NON_VERIFICA = ("che il dato si riferisca proprio alla voce o all'atto dell'accusa; "
                "che l'accusa sia giusta. I 5 errori misurati erano tutti di questo tipo: dato presente, "
                "ma di un'altra voce o di un altro atto")


def _pct(x: float) -> str:
    return f"{round(x * 100)}%"


def dichiarazione(prova_tipo: dict | None, tipo: str | None) -> str | None:
    """Frase per il lettore accanto al rilievo. None se non c'è un esito eseguito."""
    if not isinstance(prova_tipo, dict):
        return None
    esito = prova_tipo.get("esito")
    if esito == "regge":
        k, n, lo, _ = REGGE.get(tipo or "", REGGE["tutti"])
        cosa = COSA_VERIFICA.get(tipo or "", "il dato citato è presente nel documento")
        return (f"Controllo automatico: {cosa}. Sui rendiconti di enti nuovi questo controllo è risultato giusto "
                f"{k} volte su {n} (stima prudente: almeno {_pct(lo)}; su altri documenti non è misurato). "
                f"Non controlla che il dato sia proprio quello di cui parla l'accusa: gli errori misurati erano "
                f"di questo tipo. Il verdetto non dipende da questo controllo.")
    if esito == "incoerente":
        k, n = INCOERENTE
        return (f"Controllo automatico: valore affermato e valore atteso coincidono, quindi la forma "
                f"strutturata del rilievo è sbagliata e l'accusa va letta. Sui rendiconti di enti nuovi è successo {n} volte "
                f"e in {k} l'accusa era infondata: troppo pochi casi per una percentuale. Verdetto invariato.")
    if esito == "non_eseguibile":
        return "Controllo automatico non eseguito: " + str(prova_tipo.get("motivo") or "motivo non indicato") + "."
    return None


def nota_metodo() -> str:
    t, c, d, p = (REGGE[x] for x in ("tutti", "coerenza", "temporale", "presenza"))
    return (f"Controlli automatici (P3, taratura {TARATURA_ID}). Per alcuni rilievi il codice verifica da solo "
            f"che importi, date o termini citati sono davvero nel documento. Base dichiarata: {BASE}. "
            f"Esito 'regge' giusto in {t[0]} casi su {t[1]} ({_pct(t[0]/t[1])}; intervallo al 95% "
            f"{_pct(t[2])}–{_pct(t[3])}): importi {c[0]}/{c[1]}, date {d[0]}/{d[1]}, termini {p[0]}/{p[1]}. "
            f"Non verifica {NON_VERIFICA}. Il controllo non ha superato la soglia pre-registrata: 90% sulle "
            f"affermazioni distinte, cioè contando una volta sola quelle ripetute da più ruoli; misurato 85% "
            f"(22 su 26): per questo è un'annotazione e non cambia nessun verdetto. "
            f"Le cifre valgono per rendiconti di enti locali; su altri tipi di documento non sono misurate.")
