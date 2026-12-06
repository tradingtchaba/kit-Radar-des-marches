"""Radar : scanne 36 marchés et sort le plus clair du jour.

Python 3 seul, rien à installer. Même calcul que l'outil « humeur du marché » (outils/humeur.py),
appliqué à chaque marché, puis classement du plus clair au moins clair.
Usage : python outils/radar.py            (les 36 marchés de base)
        python outils/radar.py GC=F TSLA  (ta propre liste de symboles Yahoo)
Affiche un JSON. Aucun ordre passé, pas un conseil.
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import humeur  # noqa: E402

MARCHES = {
    "GC=F": "Or", "SI=F": "Argent", "CL=F": "Pétrole", "NG=F": "Gaz naturel", "HG=F": "Cuivre",
    "NQ=F": "Nasdaq", "ES=F": "S&P 500", "YM=F": "Dow Jones", "^GDAXI": "DAX", "^FCHI": "CAC 40",
    "^FTSE": "FTSE 100", "^N225": "Nikkei",
    "EURUSD=X": "EUR/USD", "GBPUSD=X": "GBP/USD", "JPY=X": "USD/JPY", "AUDUSD=X": "AUD/USD",
    "CHF=X": "USD/CHF", "CAD=X": "USD/CAD",
    "BTC-USD": "Bitcoin", "ETH-USD": "Ethereum", "SOL-USD": "Solana", "XRP-USD": "XRP",
    "BNB-USD": "BNB", "DOGE-USD": "Dogecoin", "ADA-USD": "Cardano", "AVAX-USD": "Avalanche",
    "LINK-USD": "Chainlink", "LTC-USD": "Litecoin",
    "AAPL": "Apple", "NVDA": "Nvidia", "TSLA": "Tesla", "MSFT": "Microsoft", "AMZN": "Amazon",
    "META": "Meta", "MC.PA": "LVMH", "TTE.PA": "TotalEnergies",
}


def lire(sym):
    try:
        meta, B = humeur.bougies(sym)
        if len(B) < 150:
            return dict(symbole=sym, erreur="pas assez d'historique")
        r = humeur.analyser(B)
        return dict(symbole=sym, nom=MARCHES.get(sym) or meta.get("shortName") or sym,
                    etat=r["etat"], certitude_pct=r["certitude_pct"], verdict=r["verdict"],
                    strategie=r["strategie"], deuxieme_etat=r["deuxieme_etat"],
                    dernier_prix=round(B[-1][4], 4))
    except Exception as e:  # réseau ou symbole inconnu
        return dict(symbole=sym, erreur=str(e)[:120])


def main():
    syms = sys.argv[1:] or list(MARCHES)
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(lire, syms))
    ok = sorted([r for r in res if "erreur" not in r], key=lambda r: r["certitude_pct"], reverse=True)
    ko = [r for r in res if "erreur" in r]
    clairs = [r for r in ok if r["certitude_pct"] >= humeur.SEUIL]
    print(json.dumps(dict(
        marches_scannes=len(syms),
        marches_lus=len(ok),
        seuil_pct=humeur.SEUIL,
        le_plus_clair=clairs[0] if clairs else None,
        repos=not clairs,
        classement=ok,
        illisibles=ko,
    ), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
