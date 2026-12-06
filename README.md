# Le radar des marchés

**Arrête de trader le mauvais marché.** Tu tapes « radar » : Claude scanne 36 marchés en quelques secondes, les classe du plus clair au moins clair, et te sort **le marché à regarder aujourd'hui**. Si rien n'est clair : repos.
Outil gratuit de [@tradingtchaba](https://www.instagram.com/tradingtchaba/).

## 1. Avant de commencer (une seule fois)

**Claude Code**, l'outil d'Anthropic qui fait tourner tout ça. Il demande un abonnement Claude payant (Pro ou plus).

- **Windows** : ouvre PowerShell (menu Démarrer, tape « PowerShell ») et colle cette ligne :
  ```
  irm https://claude.ai/install.ps1 | iex
  ```
- **Mac** : ouvre Terminal et colle cette ligne :
  ```
  curl -fsSL https://claude.ai/install.sh | bash
  ```

**Python 3** : installe-le depuis [python.org/downloads](https://www.python.org/downloads/). Sur Windows, coche **« Add python.exe to PATH »** au début de l'installation.

## 2. Démarrer

1. **Télécharge l'outil** : bouton vert **Code** en haut de cette page, puis **Download ZIP**. Dézippe le dossier où tu veux.
2. **Lance-le** :
   - **Windows** : double-clique sur **DEMARRER** (le fichier `DEMARRER.bat`), dans le dossier.
   - **Mac** : ouvre Terminal, tape `cd ` (avec l'espace), glisse le dossier dans la fenêtre, Entrée. Puis tape `claude "démarre"` et Entrée.
3. **La première fois**, Claude demande si tu fais confiance à ce dossier : réponds oui.

C'est tout. Claude vérifie ton installation et lance tout de suite ton premier radar sur les 36 marchés.

## 3. Ce que tu peux taper

| Tu tapes | Tu obtiens |
|---|---|
| `radar` | le classement des 36 marchés et le plus clair du jour |
| `humeur du nasdaq`, `humeur de l'or`... | le détail d'un marché |
| `radar GC=F TSLA BTC-USD` | le radar sur ta propre liste (symboles Yahoo Finance) |
| `ma liste : or, nasdaq, tesla` | Claude enregistre ta liste pour les prochains radars |

## Ce que tu reçois

```
Radar · 36 marchés · 1 h
1. Nasdaq (NQ=F)    DESCEND  94 %
2. Or (GC=F)        MONTE    81 %
3. CAC 40 (^FCHI)   MONTE    61 %
...
Le plus clair aujourd'hui : Nasdaq, DESCEND, 94 %
Stratégie qui colle : vendre les rebonds
```

Si aucun marché ne passe 80 % : « Aucun marché clair aujourd'hui. Repos. »

## Les 36 marchés scannés

- **Matières premières** : or, argent, pétrole, gaz naturel, cuivre
- **Indices** : Nasdaq, S&P 500, Dow Jones, DAX, CAC 40, FTSE 100, Nikkei
- **Devises** : EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CHF, USD/CAD
- **Crypto** : bitcoin, ethereum, solana, XRP, BNB, dogecoin, cardano, avalanche, chainlink, litecoin
- **Actions** : Apple, Nvidia, Tesla, Microsoft, Amazon, Meta, LVMH, TotalEnergies

## Comment il calcule

Pour chaque marché, sur les bougies 1 heure des 3 derniers mois (données publiques Yahoo Finance), il lit l'état : MONTE, DESCEND, STAGNE ou CASSURE en préparation. Il mesure la pente de la tendance, sa force (ADX), la largeur des bandes de Bollinger et la compression des bougies. La certitude, c'est la note du meilleur état, moins une pénalité si le marché hésite entre deux états. Le radar classe ensuite les marchés par certitude. Sous 80 % : pas de trade.

C'est une lecture statistique simple, pas une prédiction. Tout le calcul est dans `outils/`, tu peux tout lire.

## Un souci ?

- **« claude n'est pas reconnu »** : Claude Code n'est pas installé, ou la fenêtre était déjà ouverte pendant l'installation. Refais la partie 1, ferme tout, relance.
- **« Python est introuvable »** : installe Python (partie 1) en cochant « Add python.exe to PATH », puis relance.
- **Windows affiche un avertissement sur `DEMARRER.bat`** : c'est un simple fichier texte, tu peux l'ouvrir avec le Bloc-notes pour le lire. Tu peux aussi t'en passer : dans le dossier, clique dans la barre d'adresse, tape `cmd`, Entrée, puis tape `claude`.
- **Claude demande une autorisation** : il veut lancer `outils/radar.py` ou enregistrer un fichier dans ce dossier. Réponds oui.
- **Pas de données pour un marché** : il est peut-être fermé, ou le nom n'est pas reconnu. Essaie un autre nom, ou son symbole.
- **Autre chose** : écris ton problème à Claude, tel quel. Il connaît ce dossier.

## À savoir

- Aucun abonnement de données : les prix viennent de Yahoo Finance, publics et gratuits, parfois en retard de quelques minutes.
- « Le plus clair » ne veut pas dire « à acheter » : ça veut dire que la lecture du marché y est la plus nette.
- L'outil **ne passe aucun ordre** et ne se connecte à aucun courtier.
- **Ce n'est pas un conseil en investissement.** Le trading peut faire perdre de l'argent. C'est toi qui décides, toujours.

## Ce qu'il y a dedans

| Fichier ou dossier | À quoi il sert | Tu y touches ? |
|---|---|---|
| `DEMARRER.bat` | lance l'outil sur Windows, en double-cliquant | oui, pour démarrer |
| `README.md` | cette page | à lire |
| `CLAUDE.md` | les règles que Claude suit dans ce dossier | non |
| `.claude/` | la commande `/radar` et les autorisations ([détail](.claude/README.md)) | non |
| `outils/` | le scan et le calcul ([détail](outils/README.md)) | non |
| `config.exemple.json` | modèle de réglages. Claude crée ton `config.json` quand tu lui donnes ta liste | non |
| `LICENSE` | licence MIT : tu peux modifier et partager | non |

Licence MIT.
