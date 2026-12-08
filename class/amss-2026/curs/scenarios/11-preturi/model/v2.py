"""V2 (istoric): revizuirea discutată la Cursul 11. Exemplu didactic.

Produsul nu mai are un preț suprascris, ci un istoric de înregistrări de preț
(ziua din care se aplică, prețul). Prețul curent, prețul vechi și prețul de
referință se calculează din istoric. O înregistrare cu ziua în viitor este un
preț programat (C2). Zilele sunt numere întregi (ziua 1 = 1 noiembrie).
"""
nume = {}
istoric = {}


def adauga(cod, nume_produs, pret, ziua):
    nume[cod] = nume_produs
    istoric[cod] = [(ziua, pret)]


def stabileste_pretul(cod, pret, ziua):
    istoric[cod] = sorted(istoric[cod] + [(ziua, pret)])


def pret_in(cod, ziua):
    """Prețul aplicat în ziua dată; None dacă istoricul începe mai târziu."""
    aplicate = [pret for z, pret in istoric[cod] if z <= ziua]
    return aplicate[-1] if aplicate else None


def pret_curent(cod, azi):
    return pret_in(cod, azi)


def pret_de_referinta(cod, azi, minim_din_ce_avem=False):
    """Cel mai mic preț din cele 30 de zile dinaintea zilei din care se aplică prețul curent.

    Dacă istoricul nu acoperă toată fereastra, referința este necunoscută (None).
    Cu minim_din_ce_avem=True se ia minimul zilelor cunoscute: o alegere pe care
    o comparăm la migrare, nu comportamentul lui V2.
    """
    inceput = max(z for z, _ in istoric[cod] if z <= azi)
    fereastra = [pret_in(cod, z) for z in range(inceput - 30, inceput)]
    cunoscute = [pret for pret in fereastra if pret is not None]
    if minim_din_ce_avem:
        return min(cunoscute) if cunoscute else None
    return None if len(cunoscute) < len(fereastra) else min(cunoscute)


def eticheta(cod, azi, minim_din_ce_avem=False):
    pret = pret_in(cod, azi)
    referinta = pret_de_referinta(cod, azi, minim_din_ce_avem)
    if referinta is not None and pret < referinta:
        procent = round(100 * (referinta - pret) / referinta)
        return f"{nume[cod]}: {pret} lei (redus de la {referinta} lei, -{procent}%)"
    return f"{nume[cod]}: {pret} lei"
