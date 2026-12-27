"""Mariana — registro delle soglie del motore e del loro stato di taratura.

Ogni voce: valore in uso, stato (TARATA, TARATA_CON_LIMITI, NON_TARATA, SOLO_REGISTRO), dove sta, metodo e riferimento.
Una soglia NON_TARATA resta in uso ma va citata come ipotesi. Aggiornare questo registro a ogni nuova calibrazione.
"""
SOGLIE = {
    "type1_calibrazione_default": dict(valore="benchmarks/type1_calibration/_calibration.jsonl", stato="TARATA",
        dove="pipeline.py", metodo="batteria general-v3 (48 valide, 12 invalide), FDR 0 [0; 0,074]",
        rif="calibrazioni/ESITI_lotto1.md C1"),
    "_MIN_QUOTE_CHARS": dict(valore=30, stato="TARATA_CON_LIMITI", dove="grounding.py",
        metodo="frequenza di corrispondenze casuali di frammenti da documenti diversi; minimo L con limite superiore 95% <= 1%",
        rif="calibrazioni/ESITI_lotto1.md C2", limiti="corpus piccolo (3 documenti inglesi, 2 italiani dello stesso autore)"),
    "_MIN_CONTEXT_CHARS": dict(valore=12, stato="NON_TARATA", dove="grounding.py (rischio da negazione)",
        metodo="valore originale; il segnale non accetta prove"),
    "length_bias_threshold": dict(valore=0.5, stato="NON_TARATA", dove="adjudication_guard.py",
        metodo="la calibrazione C3 mostra falsi allarmi fuori controllo; la permutazione e' disponibile come registro",
        rif="calibrazioni/ESITI_lotto1.md C3"),
    "repr_z_forte": dict(valore=3.5, stato="TARATA_CON_LIMITI", dove="repr_validator.py",
        metodo="falsi allarmi per elemento su dati normali: 1,5% con n = 10, 0,36% con n = 30, 0,11% con n = 100",
        rif="calibrazioni/ESITI_lotto1.md C4", limiti="valida per n >= 30 e dati circa simmetrici; con code pesanti o asimmetria 3-9% per elemento"),
    "repr_z_debole": dict(valore=2.0, stato="SOLO_REGISTRO", dove="repr_validator.py",
        metodo="falsi allarmi per elemento 5-16%: da leggere, non prova", rif="calibrazioni/ESITI_lotto1.md C4"),
    "DEEP_CAUSAL_MIN_FINDINGS": dict(valore=5, stato="NON_TARATA", dove="layer_policy.py", metodo="lotto 2 (batterie con radici piantate)"),
    "_ALL_HELD_MIN": dict(valore=5, stato="NON_TARATA", dove="gates.py", metodo="lotto 2"),
    "coerenza_apparente": dict(valore=0.6, stato="NON_TARATA", dove="meta_epistemic.py", metodo="lotto 2"),
    "revisore_discriminante": dict(valore="AUC >= 0,7 e FDR <= 0,2", stato="NON_TARATA", dove="meta_epistemic.py", metodo="lotto 2"),
    "max_fdr_negazioni": dict(valore=0.2, stato="NON_TARATA", dove="negation_spectrometry.py", metodo="lotto 2"),
    "weak_threshold_supporto": dict(valore=0.6, stato="NON_TARATA", dove="support_geometry.py", metodo="lotto 2"),
    "criterio_condanna": dict(valore="80 / 40", stato="NON_TARATA", dove="criterion.py", metodo="non usato nel percorso del core"),
}
def non_tarate():
    return [k for k,v in SOGLIE.items() if v["stato"]=="NON_TARATA"]
