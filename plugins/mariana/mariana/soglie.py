"""Mariana — registro delle soglie del motore e del loro stato di taratura.

Ogni voce: valore in uso, stato (TARATA, TARATA_CON_LIMITI, NON_TARATA, SOLO_REGISTRO, FUORI_PERCORSO, POLITICA, INERTE, REGOLA_ESPLICITA), dove sta, metodo e riferimento.
Una soglia NON_TARATA resta in uso ma va citata come ipotesi. Aggiornare questo registro a ogni nuova calibrazione.
"""
SOGLIE = {
    "type1_calibrazione_default": dict(valore="benchmarks/type1_calibration/_calibration.jsonl", stato="TARATA",
        dove="pipeline.py", metodo="batteria general-v3 (48 valide, 12 invalide), FDR 0 [0; 0,074]",
        rif="calibrazioni/ESITI_lotto1.md C1", limiti="la batteria general-v3 con le etichette e' pubblica (ereditata dal motore originale): possibile contaminazione; serve una batteria privata (general-v4)"),
    "_MIN_QUOTE_CHARS": dict(valore=30, stato="TARATA_CON_LIMITI", dove="grounding.py",
        metodo="frequenza di corrispondenze casuali di frammenti da documenti diversi; minimo L con limite superiore 95% <= 1%",
        rif="calibrazioni/ESITI_lotto1.md C2", limiti="corpus piccolo; su 15 documenti reali 1,5% (sopra il criterio 1%): curva piatta, la lunghezza non controlla il rischio; metrica indiretta non validata"),
    "_MIN_QUOTE_CHARS_UNICA": dict(valore=16, stato="TARATA_CON_LIMITI", dove="grounding.py",
        metodo="citazioni 16-29 caratteri accettate se uniche nel testo: falsi ancoraggi (metodo C2) limite sup. 95% <= 0,77% per L 16-29; recupera 4/4 citazioni vere brevi delle corse reali",
        rif="calibrazioni/ESITI_lotto2D.md", limiti="corpus piccolo; su 15 documenti reali il falso ancoraggio e' circa 2% a ogni lunghezza (testo condiviso, non caso): la metrica e' un indicatore indiretto non validato"),
    "_MIN_CONTEXT_CHARS": dict(valore=12, stato="INERTE", dove="grounding.py (rischio da negazione)",
        metodo="dominata dalla lunghezza minima delle citazioni accettate (16 da lotto 2D, prima 30): mai raggiunta sotto 16; sorvegliata da test",
        rif="calibrazioni/ESITI_lotto2B.md D1"),
    "length_bias_threshold": dict(valore=0.5, stato="NON_TARATA", dove="adjudication_guard.py (solo API: fuori dal percorso dei verdetti)",
        metodo="la calibrazione C3 mostra falsi allarmi fuori controllo; la permutazione e' disponibile come registro",
        rif="calibrazioni/ESITI_lotto1.md C3"),
    "repr_z_forte": dict(valore=3.5, stato="TARATA_CON_LIMITI", dove="repr_validator.py (solo API: fuori dal percorso dei verdetti)",
        metodo="falsi allarmi per elemento su dati normali: 1,5% con n = 10, 0,36% con n = 30, 0,11% con n = 100",
        rif="calibrazioni/ESITI_lotto1.md C4", limiti="valida per n >= 30 e dati circa simmetrici; con code pesanti o asimmetria 3-9% per elemento"),
    "repr_z_debole": dict(valore=2.0, stato="SOLO_REGISTRO", dove="repr_validator.py (solo API: fuori dal percorso dei verdetti)",
        metodo="falsi allarmi per elemento 5-16%: da leggere, non prova", rif="calibrazioni/ESITI_lotto1.md C4"),
    "DEEP_CAUSAL_MIN_FINDINGS": dict(valore=5, stato="NON_TARATA", dove="layer_policy.py",
        metodo="batteria 2B: non discriminata (l'innesco 'stessa cella' scatta in 9/12); vincolo: radice con m membri verificabile alla cieca solo con >= 2m+2 rilievi",
        rif="calibrazioni/ESITI_lotto2B.md"),
    "_ALL_HELD_MIN": dict(valore=5, stato="NON_TARATA", dove="gates.py",
        metodo="batteria 2B: mai scattata (0/12); corse reali: 2 casi 'tutto regge' con 14 e 16 rilievi, quindi ogni soglia 3-14 equivalente",
        rif="calibrazioni/ESITI_lotto2B.md; docs/DATI_REALI.md"),
    "coerenza_apparente": dict(valore=0.6, stato="REGOLA_ESPLICITA", dove="meta_epistemic.py",
        metodo="a livello 1 mai decisiva; a livello >= 2 equivale a: tutto regge E nessun esperto E nessun limite dichiarato E copertura incompleta. Mai scattata in 47 corse reali",
        rif="calibrazioni/ESITI_lotto2B.md D2"),
    "revisore_discriminante": dict(valore="AUC >= 0,7 e FDR <= 0,2", stato="POLITICA", dove="meta_epistemic.py (falsification_type1, solo API)",
        metodo="soglia di politica, fuori dal percorso dei verdetti; con la calibrazione attuale (0/48, limite sup. 95% 0,074) l'etichetta e' stabile per AUC 0,6-0,8 e FDR 0,1-0,3; con 0/6 e 0/24 non lo era",
        rif="calibrazioni/ESITI_lotto2A.md V4"),
    "max_fdr_negazioni": dict(valore=0.2, stato="POLITICA", dove="negation_spectrometry.py (admit, solo API)",
        metodo="soglia di politica, fuori dal percorso dei verdetti (test_fuori_percorso)", rif="calibrazioni/ESITI_lotto2A.md V4"),
    "weak_threshold_supporto": dict(valore=0.6, stato="NON_TARATA", dove="support_geometry.py (solo API: fuori dal percorso dei verdetti)", metodo="lotto 2, priorita' bassa"),
    "criterio_condanna": dict(valore="80 / 40", stato="FUORI_PERCORSO", dove="criterion.py",
        metodo="nessun modulo del core lo importa e i verdetti non cambiano se lo si rende inutilizzabile; va tarato prima di collegarlo",
        rif="calibrazioni/ESITI_lotto2A.md V2"),
    "peso_contraddizione": dict(valore=1.6, stato="FUORI_PERCORSO", dove="evidence_pairing.py",
        metodo="ordina i passaggi da mostrare; fuori dal percorso dei verdetti (test_fuori_percorso)", rif="calibrazioni/ESITI_lotto2A.md V3"),
    "vocabolario_rigido": dict(valore="valore fuori vocabolario -> INVALID_RUN", stato="POLITICA", dove="vocabolario.py, pipeline.py",
        metodo="regola, non soglia: 16 giri reali su 58 avevano valori sostituiti in silenzio", rif="calibrazioni/ESITI_lotto2A.md V1"),
}
def non_tarate():
    return [k for k,v in SOGLIE.items() if v["stato"]=="NON_TARATA"]

# Modulo che contiene ciascuna soglia, e se la soglia agisce nel percorso dei verdetti (pipeline -> import relativi).
# Verificato da tests/test_soglie_registro.py: un modulo fuori dal grafo del core non può dichiararsi NEL_PERCORSO.
MODULO = {'type1_calibrazione_default': 'pipeline', '_MIN_QUOTE_CHARS': 'grounding', '_MIN_QUOTE_CHARS_UNICA': 'grounding', '_MIN_CONTEXT_CHARS': 'grounding', 'length_bias_threshold': 'adjudication_guard', 'repr_z_forte': 'repr_validator', 'repr_z_debole': 'repr_validator', 'DEEP_CAUSAL_MIN_FINDINGS': 'layer_policy', '_ALL_HELD_MIN': 'gates', 'coerenza_apparente': 'meta_epistemic', 'revisore_discriminante': 'meta_epistemic', 'max_fdr_negazioni': 'negation_spectrometry', 'weak_threshold_supporto': 'support_geometry', 'criterio_condanna': 'criterion', 'peso_contraddizione': 'evidence_pairing', 'vocabolario_rigido': 'vocabolario'}
FUORI_PER_FUNZIONE = ['max_fdr_negazioni', 'revisore_discriminante']   # modulo raggiungibile, ma la funzione che usa la soglia è solo API (test_fuori_percorso)


def nel_percorso(nome, moduli_core):
    return MODULO[nome] in moduli_core and nome not in FUORI_PER_FUNZIONE


def non_tarate_nel_percorso(moduli_core):
    return [k for k in non_tarate() if nel_percorso(k, moduli_core)]
