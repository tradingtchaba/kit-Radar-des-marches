# Le radar des marchés

**Arrête de trader le mauvais marché.** Tu tapes « radar » : Claude scanne 30 marchés en quelques secondes, les classe du plus clair au moins clair, et te sort **le marché à regarder aujourd'hui**. Si rien n'est clair : repos.
Outil gratuit de [@tradingtchaba](https://www.instagram.com/tradingtchaba/).

## Démarrer en 3 clics

1. **Télécharge l'outil** : bouton vert **Code** en haut de cette page, puis **Download ZIP**. Dézippe le dossier.
2. **Ouvre le dossier avec [Claude Code](https://claude.com/claude-code)** : dans un terminal, va dans le dossier et tape `claude`.
3. **Tape : `démarre`**, puis **`radar`**.

## Ce que tu reçois

```
Radar · 30 marchés · 1 h
1. Nasdaq (NQ=F)    DESCEND  94 %
2. Or (GC=F)        MONTE    81 %
3. CAC 40 (^FCHI)   MONTE    61 %
...
Le plus clair aujourd'hui : Nasdaq, DESCEND, 94 %
Stratégie qui colle : vendre les rebonds
```

Ensuite, pour le détail d'un marché : `humeur du nasdaq`, `humeur de l'or`...

## Les 30 marchés scannés

- **Matières premières** : or, argent, pétrole, gaz naturel, cuivre
- **Indices** : Nasdaq, S&P 500, Dow Jones, DAX, CAC 40, FTSE 100, Nikkei
- **Devises** : EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CHF, USD/CAD
- **Crypto** : bitcoin, ethereum, solana, XRP
- **Actions** : Apple, Nvidia, Tesla, Microsoft, Amazon, Meta, LVMH, TotalEnergies

Tu veux ta propre liste ? Tape `radar GC=F TSLA BTC-USD` (symboles Yahoo Finance), ou mets-la dans `config.json`.

## Comment il calcule

Pour chaque marché, sur les bougies 1 heure des 3 derniers mois (données publiques Yahoo Finance), il lit l'état : MONTE, DESCEND, STAGNE ou CASSURE en préparation. Il mesure la pente de la tendance, sa force (ADX), la largeur des bandes de Bollinger et la compression des bougies. La certitude, c'est la note du meilleur état, moins une pénalité si le marché hésite entre deux états. Le radar classe ensuite les marchés par certitude. Sous 80 % : pas de trade.

C'est une lecture statistique simple, pas une prédiction. Tout le calcul est dans `outils/`, tu peux tout lire.

## À savoir

- Il te faut seulement **Python 3** (déjà sur Mac ; sur Windows : [python.org](https://www.python.org/downloads/)). Rien d'autre à installer, aucun abonnement.
- « Le plus clair » ne veut pas dire « à acheter » : ça veut dire que la lecture du marché y est la plus nette.
- L'outil **ne passe aucun ordre** et ne se connecte à aucun courtier.
- **Ce n'est pas un conseil en investissement.** Le trading peut faire perdre de l'argent. C'est toi qui décides, toujours.

## Ce qu'il y a dedans

```
CLAUDE.md                 les règles que Claude suit
.claude/commands/radar.md le déroulé et le format de la réponse
outils/radar.py           le scan des 30 marchés
outils/humeur.py          le calcul de l'état et de la certitude
config.exemple.json       ta liste (facultatif)
```

Licence MIT.
