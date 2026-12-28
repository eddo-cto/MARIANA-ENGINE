from mariana.stillicidio_fonti import gocce, origini, verifica_dichiarazione

T = {
    "gu": "Il compenso del delegato alle vendite è pari al 40 per cento del compenso base, oltre al rimborso del 10 per cento.",
    "blog1": "Al delegato alle vendite spetta il 40 per cento del compenso base, più il rimborso forfettario del 10 per cento.",
    "copia": "Il compenso del delegato alle vendite è pari al 40 per cento del compenso base, oltre al rimborso del 10 per cento.",
    "errA": "Secondo la circolare il compenso è il 35 per cento del compenso base, aliquota agevolata per immobili rurali.",
    "errB": "Ricordiamo che il compenso è il 35 per cento del compenso base, aliquota agevolata per immobili rurali e terreni.",
}


def test_copia_letterale_stessa_origine():
    ok, g = verifica_dichiarazione(T, "gu", "copia")
    assert ok and g["g3"] == 2


def test_errore_condiviso_e_goccia_forte():
    g = gocce(T)[("errA", "errB")]
    assert g["g2"] == 3 and g["somma"] >= 3


def test_valori_veri_condivisi_non_bastano_da_soli():
    g = gocce({"a": "Il tasso è 40 e 10.", "b": "Valori: 40 e 10, nient'altro in comune qui."})[("a", "b")]
    assert g["g2"] == 0 and g["somma"] < 3


def test_origini_raggruppa():
    o = origini(T)
    assert {"gu", "copia"} <= next(s for s in o if "gu" in s)
    assert {"errA", "errB"} in o


def test_deterministico():
    assert gocce(T) == gocce(dict(T))


def test_copia_verificata_ignora_i_soli_valori():
    from mariana.stillicidio_fonti import copia_verificata
    t = {"a": "Il tasso è 40 e il rimborso 10.", "b": "Valori ufficiali: 40 e 10."}
    assert not copia_verificata(t, "a", "b")[0]
    assert copia_verificata(T, "gu", "copia")[0]
