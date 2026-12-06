---
description: Le radar - scanne 36 marchés, les classe du plus clair au moins clair, et sort le marché à regarder aujourd'hui. Repos si rien ne passe 80 %.
argument-hint: (vide) | ta liste de symboles Yahoo, ex. GC=F TSLA BTC-USD
---

## 1. La liste
- Si l'utilisateur donne des symboles (« $ARGUMENTS »), utilise-les.
- Sinon, si `config.json` contient une liste `symboles` non vide, utilise-la.
- Sinon : les 36 marchés de base (rien à passer au script).

## 2. Le scan
Lance `python outils/radar.py [symboles...]` (sur Mac `python3`). Un seul appel, il scanne tout.

## 3. La réponse
Affiche exactement ce format (les 5 premiers du classement) :

```
Radar · <N> marchés · 1 h
1. <Nom> (<symbole>)   <ÉTAT>   <N> %
2. ...
3. ...
4. ...
5. ...
Le plus clair aujourd'hui : <Nom>, <ÉTAT>, <N> %
Stratégie qui colle : <stratégie>
```

- Si `repos` est vrai : remplace les deux dernières lignes par « Aucun marché clair aujourd'hui (rien ne passe 80 %). Repos. »
- Puis 2 lignes simples : pourquoi celui-là est le plus clair, et ce qu'il faudrait voir pour que ça change. Si son deuxième état est proche, dis-le.
- Si des marchés sont dans `illisibles`, dis-le en une ligne.
- Propose : « Pour le détail : humeur de <marché> ».

Termine par : « Lecture automatique, pas un conseil. C'est toi qui décides. »

## 4. L'historique
Ajoute une ligne à `historique.csv` (crée-le avec l'en-tête `date_utc,plus_clair,etat,certitude,marches_lus` s'il n'existe pas ; « repos » si aucun).
