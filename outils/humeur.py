"""Humeur du marché : dans quel état est le marché, et à quel point c'est clair.

Python 3 seul, rien à installer. Données publiques Yahoo Finance (bougies 1 heure).
Usage : python outils/humeur.py GC=F        (or)
        python outils/humeur.py BTC-USD     (bitcoin)
Affiche un JSON. Aucun ordre passé, pas un conseil.
"""
import json
import sys
import urllib.request

SEUIL = 80  # sous ce niveau de certitude : pas de trade

STRATEGIES = {
    "MONTE": "Suivre la tendance : acheter les replis",
    "DESCEND": "Suivre la tendance : vendre les rebonds",
    "STAGNE": "Acheter bas, vendre haut dans la zone",
    "CASSURE": "Attendre la sortie de la zone, puis suivre",
}


def bougies(symbole):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbole}?interval=60m&range=3mo"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.load(r)["chart"]["result"][0]
    q = d["indicators"]["quote"][0]
    B = [
        (t, o, h, l, c)
        for t, o, h, l, c in zip(d["timestamp"], q["open"], q["high"], q["low"], q["close"])
        if None not in (o, h, l, c)
    ]
    return d["meta"], B


def ema(v, n):
    k, e, out = 2 / (n + 1), v[0], []
    for x in v:
        e = x * k + e * (1 - k)
        out.append(e)
    return out


def wilder(v, n):
    out, s = [], sum(v[:n]) / n
    for i, x in enumerate(v):
        if i >= n:
            s = (s * (n - 1) + x) / n
        out.append(s)
    return out


def borne(x, a, b):
    """0 si x <= a, 1 si x >= b, linéaire entre les deux."""
    if b == a:
        return 1.0 if x >= b else 0.0
    return max(0.0, min(1.0, (x - a) / (b - a)))


def analyser(B):
    H = [b[2] for b in B]
    L = [b[3] for b in B]
    C = [b[4] for b in B]
    tr = [H[0] - L[0]] + [max(H[i] - L[i], abs(H[i] - C[i - 1]), abs(L[i] - C[i - 1])) for i in range(1, len(C))]
    atr = wilder(tr, 14)
    pdm = [0.0] + [max(H[i] - H[i - 1], 0) if H[i] - H[i - 1] > L[i - 1] - L[i] else 0.0 for i in range(1, len(C))]
    mdm = [0.0] + [max(L[i - 1] - L[i], 0) if L[i - 1] - L[i] > H[i] - H[i - 1] else 0.0 for i in range(1, len(C))]
    sp, sm = wilder(pdm, 14), wilder(mdm, 14)
    pdi = [100 * p / a if a else 0 for p, a in zip(sp, atr)]
    mdi = [100 * m / a if a else 0 for m, a in zip(sm, atr)]
    dx = [100 * abs(p - m) / (p + m) if p + m else 0 for p, m in zip(pdi, mdi)]
    adx = wilder(dx, 14)
    e20, e50 = ema(C, 20), ema(C, 50)

    # largeur des bandes de Bollinger (20, 2), et son rang sur les 120 dernières heures
    larg = []
    for i in range(len(C)):
        w = C[max(0, i - 19): i + 1]
        m = sum(w) / len(w)
        sd = (sum((x - m) ** 2 for x in w) / len(w)) ** 0.5
        larg.append(4 * sd / m if m else 0)
    fen = larg[-120:]
    rang = sum(1 for x in fen if x < larg[-1]) / len(fen)

    a = atr[-1]
    pente = (e50[-1] - e50[-21]) / a if a else 0  # pente de la moyenne 50 sur 20 heures, en ATR
    ecart = (C[-1] - e50[-1]) / a if a else 0
    compression = (sum(tr[-10:]) / 10) / (sum(tr[-100:]) / 100)
    adx_n, pdi_n, mdi_n = adx[-1], pdi[-1], mdi[-1]

    # chaque état a 4 critères notés de 0 à 1 ; la certitude = la moyenne du meilleur état
    crit = {
        "MONTE": [borne(pente, 0.3, 1.5), borne(adx_n, 18, 30), borne(pdi_n - mdi_n, 0, 12),
                  1.0 if C[-1] > e20[-1] > e50[-1] else 0.0],
        "DESCEND": [borne(-pente, 0.3, 1.5), borne(adx_n, 18, 30), borne(mdi_n - pdi_n, 0, 12),
                    1.0 if C[-1] < e20[-1] < e50[-1] else 0.0],
        "STAGNE": [1 - borne(abs(pente), 0.3, 1.2), 1 - borne(adx_n, 15, 25), 1 - borne(abs(ecart), 1, 3),
                   borne(rang, 0.2, 0.5) * (1 - borne(rang, 0.8, 1.0))],
        "CASSURE": [1 - borne(rang, 0.05, 0.3), 1 - borne(compression, 0.55, 0.9), 1 - borne(adx_n, 15, 25),
                    1 - borne(abs(ecart), 0.5, 2)],
    }
    notes = {k: sum(v) / len(v) for k, v in crit.items()}
    tri = sorted(notes.items(), key=lambda kv: kv[1], reverse=True)
    etat, note = tri[0]
    second, note2 = tri[1]
    certitude = note * 100
    if note - note2 < 0.15:  # deux états presque à égalité : le marché n'est pas clair
        certitude -= (0.15 - (note - note2)) * 100
    certitude = int(round(max(0, min(99, certitude))))
    return dict(
        etat=etat,
        certitude_pct=certitude,
        seuil_pct=SEUIL,
        verdict="FEU VERT" if certitude >= SEUIL else "PAS DE TRADE",
        strategie=STRATEGIES[etat],
        deuxieme_etat=second,
        notes_pct={k: int(round(v * 100)) for k, v in notes.items()},
        mesures=dict(
            pente_moyenne50_en_atr=round(pente, 2),
            adx=round(adx_n, 1),
            di_plus=round(pdi_n, 1),
            di_moins=round(mdi_n, 1),
            rang_largeur_bandes=round(rang, 2),
            compression_10h_sur_100h=round(compression, 2),
            ecart_prix_moyenne50_en_atr=round(ecart, 2),
            atr_1h=round(a, 4),
        ),
    )


def main():
    if len(sys.argv) < 2:
        print("Usage : python outils/humeur.py <symbole Yahoo>   (ex. GC=F, NQ=F, BTC-USD, AAPL)")
        sys.exit(1)
    sym = sys.argv[1]
    try:
        meta, B = bougies(sym)
    except Exception as e:  # réseau ou symbole inconnu
        print(json.dumps({"erreur": f"Données introuvables pour {sym} : {e}"}, ensure_ascii=False))
        sys.exit(2)
    if len(B) < 150:
        print(json.dumps({"erreur": f"Pas assez d'historique pour {sym} ({len(B)} bougies)"}, ensure_ascii=False))
        sys.exit(2)
    import datetime
    r = analyser(B)
    r = dict(
        symbole=sym,
        nom=meta.get("shortName") or meta.get("longName") or sym,
        dernier_prix=round(B[-1][4], 4),
        derniere_bougie_utc=datetime.datetime.fromtimestamp(B[-1][0], datetime.timezone.utc).strftime("%d/%m/%Y %H:%M"),
        bougies_1h_lues=len(B),
        **r,
    )
    print(json.dumps(r, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
