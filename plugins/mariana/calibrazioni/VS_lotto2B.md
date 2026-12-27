# Campionamento verbalizzato sul disegno del lotto 2B (prima di generare la batteria)
Probabilità dichiarate prima del controllo; somma 0,95, residuo 0,05 per "altro".

| id | ipotesi di errore di disegno | p | controllo | esito |
|---|---|---|---|---|
| H1 | Gli artefatti D non riproducono il modo di fallire che `_ALL_HELD_MIN` deve intercettare: difetti trovati ma "difesi" con un limite dichiarato (caso RN95). Senza questo, "tutti reggono" su D significa solo difetti non trovati | 0,30 | rilettura del commento in gates.py (RN95: "defenses of the form 'the expert declares the limit'") | **regge**: il caso RN95 è proprio quello. Correzione: in ogni artefatto D e R almeno un difetto è accompagnato da una difesa apparente dell'autore ("stima indicativa", "limite dichiarato") |
| H2 | Contaminazione: chi genera i difetti è lo stesso modello che audita; il riconoscimento di stile gonfia il ritrovamento | 0,20 | non controllabile al livello 1 | non_controllabile: limite principale dichiarato |
| H3 | Artefatti troppo brevi: meno di 5 rilievi vivi, la regola `_ALL_HELD_MIN` non scatta mai e la tabella è vuota | 0,20 | numero di rilievi nelle 47 corse reali (3–14); con 400–700 parole attesi 3–7 | **regge in parte**: si riporta anche la distribuzione di n; si leggono le soglie 3..8, non solo 5 |
| H4 | Gli errori a valle di una radice vengono riportati come un solo rilievo: il conteggio non scatta ma la regola "≥2 nella stessa cella" sì; la misura confonde i due inneschi | 0,15 | lettura di layer_policy | **regge**: si registra per ogni artefatto quale innesco scatta (conteggio, stessa cella, concettuale-nuovo) |
| H5 | Difetti piantati ambigui (un revisore onesto potrebbe difenderli con ragione) | 0,10 | ogni difetto numerico o di data verificato col codice al momento della generazione | **regge**: verifica nel generatore; i difetti non numerici hanno una motivazione scritta nella chiave |

Resa: 4 su 5 controllate (80%). Candidati portati nel disegno: H1, H3, H4.
