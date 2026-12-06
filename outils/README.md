# outils/

Le moteur de l'outil. **Tu n'as rien à faire ici** : Claude lance ces scripts tout seul quand tu tapes « radar ».

| Fichier | À quoi il sert |
|---|---|
| `radar.py` | scanne les 30 marchés en même temps et les classe du plus clair au moins clair |
| `humeur.py` | le calcul pour un marché : état (MONTE, DESCEND, STAGNE, CASSURE) et certitude |

Curieux ? Tu peux les lancer à la main, depuis le dossier de l'outil :

```
python outils/radar.py
python outils/radar.py GC=F TSLA BTC-USD
python outils/humeur.py GC=F
```

(Sur Mac : `python3`.) Ils affichent le résultat brut. Ils n'utilisent que Python, rien d'autre à installer, et ils ne passent aucun ordre.
