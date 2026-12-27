# ESITI ab3 — porta di difesa e prompt ingenuo (Haiku, 8 chiamate per braccio)
realdoc4 (18 difetti), difetti trovati per chiamata:
G  prompt con metodo Mariana e porta di difesa: 6,6,8,6,7,6,6,5 (media 6,25); falsi allarmi 0
N  stesso prompt senza porta di difesa:          9,7,7,9,9,9,6,7 (media 7,88); falsi allarmi 3 in tutto (0,38 a chiamata)
Z  prompt ingenuo scritto da agente cieco:        6,5,6,8,5,4,4,4 (media 5,25); falsi allarmi 0
Replica realdoc3 (21 difetti): G 9,38 contro N 11,12.
H1 (N − G >= 2, p < 0,05): differenza +1,62, p = 0,011. Effetto presente ma SOTTO la soglia di rilevanza fissata: H1 NON
raggiunta come formulata. Replica: +1,75, p = 0,011. Senza i 4 difetti discutibili: +1,12, p = 0,018.
H2 (falsi N − G <= 1): +0,38. Raggiunta.
H3 (G − Z >= 2): +1,00, p = 0,08. NON raggiunta: il metodo di Mariana condensato nel prompt non aggiunge difetti trovati
in modo dimostrato rispetto a un prompt ingenuo.
Esplorativo, non pre-registrato come confronto principale: N − Z = +2,62, p = 0,002.
Soglie di confidence di N: inutili (a 0,5 media 5,6; a 0,7 media 3,1): la confidence dichiarata non separa i veri dai falsi.
Falsi allarmi giudicati da Sonnet cieco al braccio: 4 su 9 non abbinati (3 sulla stessa tensione del testo originale HN,
1 su HE); 5 erano difetti inseriti citati con parole diverse.
Lettura: la porta di difesa nella fase degli auditor costa circa 1,6 difetti su 18-21 (circa 8-9 punti di richiamo),
replicato su due batterie, con un aumento di falsi allarmi piccolo. Gli altri elementi del metodo valgono circa +1 rispetto
al prompt ingenuo, non dimostrato. Limiti: test multipli (le p restano sotto 0,05 con correzione per 3 confronti),
giudice dello stesso fornitore, il braccio N chiede anche una confidence (cambia due cose insieme), corse G3 fatte in un
momento diverso.
