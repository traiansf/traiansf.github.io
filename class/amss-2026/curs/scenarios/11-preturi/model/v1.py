"""V1 (câmp în plus): modificarea locală discutată la Cursul 11. Exemplu didactic.

Produsul primește două câmpuri: cel mai mic preț înlocuit și ziua în care a
fost înlocuit. Când minimul păstrat a ieșit din fereastra de 30 de zile, îi ia
locul prețul înlocuit acum; prețurile dintre ele nu mai există nicăieri.
Zilele sunt numere întregi (ziua 1 = 1 noiembrie).
"""
produse = {}


def adauga(cod, nume, pret):
    produse[cod] = {'nume': nume, 'pret': pret, 'pret_vechi': None,
                    'pret_minim': None, 'ziua_minim': None}


def stabileste_pretul(cod, pret, azi):
    p = produse[cod]
    expirat = p['ziua_minim'] is None or azi - p['ziua_minim'] >= 30
    if expirat or p['pret'] < p['pret_minim']:
        p['pret_minim'], p['ziua_minim'] = p['pret'], azi
    p['pret_vechi'], p['pret'] = p['pret'], pret


def eticheta(cod):
    p = produse[cod]
    referinta = p['pret_minim']
    if referinta is not None and p['pret'] < referinta:
        procent = round(100 * (referinta - p['pret']) / referinta)
        return f"{p['nume']}: {p['pret']} lei (redus de la {referinta} lei, -{procent}%)"
    return f"{p['nume']}: {p['pret']} lei"
