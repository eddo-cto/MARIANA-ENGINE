# Pre-registrazione — taratura su codice, multi-corsa (27 dicembre 2026, prima di qualsiasi corsa)

Dati aperti: QuixBugs (Lin, Koppel et al. 2017; licenza MIT), 31 programmi Python autonomi con specifica nel docstring,
versione corretta e versione con un difetto di una riga, casi di prova JSON.
Costruzione: per ogni programma si sceglie a caso (seme 20261227) la versione corretta o quella difettosa (16 corrette,
15 difettose); il codice è accompagnato dalla stessa specifica; nomi neutri C01–C31; chiave privata fuori dalla
cartella degli auditor.
Corse: 3 auditor ciechi indipendenti (sotto-agenti nuovi, stesso modello: livello 1) sull'intero insieme. Ogni auditor
per ogni programma: difesa più forte prima; `condemned` sì/no; se sì, riga e controesempio eseguibile (argomenti JSON).
Misure (per corsa e aggregate):
- tipo I = programmi corretti condannati / 16; potenza = difettosi condannati / 15; intervalli di Wilson 95%;
- controesempio verificato = il programma dato e la versione corretta (oracolo noto solo al valutatore) danno uscite
  diverse sugli argomenti proposti (o il dato fallisce/supera 5 s e il corretto no);
- riproducibilità tra corse: kappa di Fleiss sulle 31 decisioni; accordo per programma;
- regola di aggregazione "maggioranza di 3" e "almeno 2 su 3 con controesempio verificato": tipo I e potenza.
Criteri di lettura (fissati ora): nessuna soglia del core cambia; il risultato è una taratura citabile
("codice-quixbugs-v1") con il suo intervallo. Kappa < 0,4 = verdetto per programma non riproducibile.
Limite principale dichiarato: QuixBugs è pubblico e noto; il modello può riconoscerlo (contaminazione). Si misura
anche se il controesempio è verificato, che non si può ricordare a memoria senza eseguire.
