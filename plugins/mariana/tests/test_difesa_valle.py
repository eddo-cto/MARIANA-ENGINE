from mariana.difesa_valle import caduta_ammessa, filtra

SRC = ("The loss before the release was EUR 7,886 million. The release of EUR 6,620 million reduced the loss to "
       "EUR 1,266 million. It includes public holidays. Notes: The numbers presented may not add up due to rounding.")


def test_citazione_non_letterale_rifiutata():
    ok, _ = caduta_ammessa({"base": "inconsistency", "quotes": ["a", "b"]}, "testo inventato", SRC)
    assert not ok


def test_difesa_che_cita_il_passo_accusato_rifiutata():
    f = {"base": "inconsistency", "quotes": ["It includes public holidays.", "The loss before the release"]}
    ok, motivo = caduta_ammessa(f, "It includes public holidays.", SRC)
    assert not ok and "accusato" in motivo


def test_difesa_su_passo_diverso_ammessa():
    f = {"base": "inconsistency", "quotes": ["It includes public holidays.", "reduced the loss to"]}
    ok, _ = caduta_ammessa(f, "Notes: The numbers presented may not add up due to rounding.", SRC)
    assert ok


def test_filtra_indici():
    fs = [{"base": "inconsistency", "quotes": ["It includes public holidays."]},
          {"base": "inconsistency", "quotes": ["The loss before the release was EUR 7,886 million."]}]
    dec = [{"j": 0, "decisione": "cade", "defense_quote": "It includes public holidays."},
           {"j": 1, "decisione": "cade", "defense_quote": "Notes: The numbers presented may not add up due to rounding."}]
    restano, reg = filtra(fs, dec, SRC)
    assert restano == [0] and len(reg) == 2


TAB = ("| Anno | Popolazione (mln) | PIL (mld USD) |\n|---|---|---|\n| 2020 | 26,21 | 40,8 |\n\n"
       "**Commento.** Nel 2020 ogni abitante corrisponde in media a 1.480 dollari di PIL. Le cifre sono arrotondate.")
QX = "| 2020 | 26,21 | 40,8 |\n\n**Commento.** Nel 2020 ogni abitante corrisponde in media a 1.480 dollari"


def test_regola_b_scarto_oltre_arrotondamento_non_cade():
    f = {"base": "execution", "execution": dict(expression="40.8*1000/26.21", result=1556.657764,
                                                 contested_quote=QX, stated_value=1480)}
    ok, motivo = caduta_ammessa(f, "Le cifre sono arrotondate.", TAB)
    assert not ok and "arrotondamento" in motivo


def test_regola_b_scarto_entro_arrotondamento_puo_cadere():
    src = TAB.replace("1.480", "1.555"); q = QX.replace("1.480", "1.555")
    f = {"base": "execution", "execution": dict(expression="40.8*1000/26.21", result=1556.657764,
                                                 contested_quote=q, stated_value=1555)}
    ok, _ = caduta_ammessa(f, "Le cifre sono arrotondate.", src)
    assert ok
