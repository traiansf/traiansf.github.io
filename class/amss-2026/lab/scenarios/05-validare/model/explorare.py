"""Explorarea modelului din Laboratorul 5 (coada de conectare la serverul unui joc).

Utilizare: python explorare.py [regula] [capacitate]
  regula: sosire | prioritari | doi_la_rand | limita | un_prioritar
          (fără argument: primele patru, cele de pe slide-uri)
  capacitate: câte tichete pot aștepta simultan (implicit 3)
Nu are dependențe; fiecare rulare dă același rezultat.

O stare a modelului: tichetele care așteaptă, în ordinea sosirii, fiecare cu
felul lui (o = obișnuit, p = prioritar) și numărul de depășiri, oprit la 3
(„3 sau mai multe”), plus câți prioritari au fost admiși la rând (numai
pentru regulile din CU_SERIE).
Evenimente: sosește(o), sosește(p) când mai este loc; admite() când așteaptă
cel puțin un tichet. Un tichet este depășit când este admis un tichet sosit
după el.
Proprietatea A3: niciun tichet nu este depășit de mai mult de două ori.
"""
import sys
from collections import deque

LIMITA = 2


def prioritar_intai(coada):
    for i, (fel, _) in enumerate(coada):
        if fel == 'p':
            return i
    return 0


def sosire(coada, serie):
    return 0


def prioritari(coada, serie):
    return prioritar_intai(coada)


def doi_la_rand(coada, serie):
    """Cel mult doi prioritari la rând, apoi un obișnuit, dacă așteaptă vreunul."""
    if serie >= 2:
        for i, (fel, _) in enumerate(coada):
            if fel == 'o':
                return i
    return prioritar_intai(coada)


def un_prioritar(coada, serie):
    """Reparația propusă la „Un loc în plus”: un singur prioritar, apoi un obișnuit."""
    if serie >= 1:
        for i, (fel, _) in enumerate(coada):
            if fel == 'o':
                return i
    return prioritar_intai(coada)


def limita(coada, serie):
    """Registrul aplică limita: cel mai vechi tichet, depășit de două ori, trece întâi."""
    if coada[0][1] >= LIMITA:
        return 0
    return prioritar_intai(coada)


REGULI = {'sosire': sosire, 'prioritari': prioritari, 'doi_la_rand': doi_la_rand, 'limita': limita,
          'un_prioritar': un_prioritar}
# Regulile care folosesc argumentul serie (câți prioritari au fost admiși la rând).
CU_SERIE = {'doi_la_rand', 'un_prioritar'}


def evenimente(regula, stare, capacitate):
    """Întoarce lista (eveniment, stare următoare) a evenimentelor permise."""
    coada, serie = stare
    rezultat = []
    if len(coada) < capacitate:
        for fel in 'op':
            rezultat.append((f'sosește({fel})', (coada + ((fel, 0),), serie)))
    if coada:
        i = REGULI[regula](coada, serie)
        fel = coada[i][0]
        noua = tuple((f, min(d + 1, LIMITA + 1)) if j < i else (f, d)
                     for j, (f, d) in enumerate(coada) if j != i)
        serie_noua = 0
        if regula in CU_SERIE:
            serie_noua = min(serie + 1, 2) if fel == 'p' else 0
        rezultat.append((f'admite()={fel}', (noua, serie_noua)))
    return rezultat


def exploreaza(regula, capacitate):
    """Parcurge în lățime toate stările accesibile din coada goală."""
    start = ((), 0)
    parinte = {start: None}
    coada = deque([start])
    tranzitii = 0
    while coada:
        s = coada.popleft()
        for ev, t in evenimente(regula, s, capacitate):
            tranzitii += 1
            if t not in parinte:
                parinte[t] = (ev, s)
                coada.append(t)
    return parinte, tranzitii


def secventa(parinte, s):
    pasi = []
    while parinte[s]:
        ev, s = parinte[s]
        pasi.append(ev)
    return list(reversed(pasi))


def raport(regula, capacitate):
    parinte, tranzitii = exploreaza(regula, capacitate)
    print(f'{regula}, cel mult {capacitate} tichete: {len(parinte)} stări accesibile, {tranzitii} tranziții')
    rele = [s for s in parinte if any(d > LIMITA for _, d in s[0])]
    if rele:
        print('  A3 (așteptare limitată): încălcată, prin', ', '.join(secventa(parinte, rele[0])))
        print('    rămân:', ', '.join(f'{f} depășit de {d}' for f, d in rele[0][0]))
    else:
        print('  A3 (așteptare limitată): respectată; depășiri maxime:',
              max((d for s in parinte for _, d in s[0]), default=0))


if __name__ == '__main__':
    reguli = [sys.argv[1]] if len(sys.argv) > 1 else ['sosire', 'prioritari', 'doi_la_rand', 'limita']
    capacitate = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    for r in reguli:
        raport(r, capacitate)
