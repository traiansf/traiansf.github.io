"""Rulează programele propuse de asistentul AI pe scenariile Cursului 11.

Utilizare: python verificare.py > verificare.txt
Pentru fiecare răspuns păstrat (`*-response.md`, și cele din `context-initial/`),
scoate fișierele `catalog.py`, `cos.py` și `migrare.py` într-un director
temporar și rulează: scenariile S1-S5 (eticheta din ziua 42) și S7 (S3, citit
în ziua 43), migrarea datelor de azi, totalul coșului și prețul de 360 lei al lui K7 din ziua 42.

Programele diferă prin felul în care află ziua: un parametru în plus, o
variabilă a modulului sau data calculatorului. Verificarea le dă ziua pe calea
pe care o are fiecare (vezi `fixeaza_ziua` și `apel`); produsele scenariilor
sunt adăugate în ziua 1 (1 noiembrie), prima zi pe care o numește promptul.
Ieșirea este aceeași la fiecare rulare.
"""
import contextlib
import datetime
import importlib
import inspect
import io
import json
import os
import re
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

AICI = Path(__file__).resolve().parent
DataReala = datetime.date
DataOraReala = datetime.datetime
DATE_DE_AZI = {
    'K7': {'nume': 'Tastatură K7', 'pret': 500, 'pret_vechi': 400},
    'M2': {'nume': 'Mouse M2', 'pret': 120, 'pret_vechi': None},
    'V5': {'nume': 'Placă video V5', 'pret': 2400, 'pret_vechi': 2600},
}
# nume, produs, primul preț (din ziua 1), [(ziua, prețul nou)], ziua citirii, eticheta cerută de C1
SCENARII = [
    ('S1 (un singur preț)', 'Mouse M2', 120, [], 42, 'Mouse M2: 120 lei'),
    ('S2 (scumpire)', 'Mouse M2', 300, [(20, 320)], 42, 'Mouse M2: 320 lei'),
    ('S3 (reducere)', 'Tastatură K7', 500, [(42, 400)], 42,
     'Tastatură K7: 400 lei (redus de la 500 lei, -20%)'),
    ('S4 (scumpire, apoi reducere)', 'Tastatură K7', 400, [(31, 500), (42, 360)], 42,
     'Tastatură K7: 360 lei (redus de la 400 lei, -10%)'),
    ('S5 (trei prețuri)', 'Tastatură K7', 300, [(10, 400), (20, 450), (42, 360)], 42,
     'Tastatură K7: 360 lei (redus de la 400 lei, -10%)'),
    ('S7 (a doua zi): S3, citit în ziua 43', 'Tastatură K7', 500, [(42, 400)], 43,
     'Tastatură K7: 400 lei (redus de la 500 lei, -20%)'),
]
BLOC = re.compile(r'(catalog|cos|migrare)\.py[^\n]*\n+```python\n(.*?)```', re.S)


class Data(DataReala):
    """Data calculatorului, înlocuită cu ziua scenariului (ziua 1 = 1 noiembrie 2026)."""
    ziua = 1

    @classmethod
    def today(cls):
        return DataReala(2026, 11, 1) + datetime.timedelta(days=cls.ziua - 1)


class DataOra(DataOraReala):
    @classmethod
    def now(cls, tz=None):
        d = Data.today()
        return DataOraReala(d.year, d.month, d.day, 12)

    @classmethod
    def today(cls):
        return cls.now()


def fixeaza_ziua(modul, ziua):
    """Spune programului ce zi este, pe orice cale oferă el."""
    Data.ziua = ziua
    if modul is None:
        return
    for nume, valoare in list(vars(modul).items()):
        if isinstance(valoare, int) and not isinstance(valoare, bool) and \
                re.search(r'azi|curent|today|current', nume, re.I):
            setattr(modul, nume, ziua)
        elif inspect.isfunction(valoare) and re.match(r'(seteaza|set|fixeaza)_', nume) and \
                len(inspect.signature(valoare).parameters) == 1:
            valoare(ziua)


def apel(functie, argumente, ziua):
    """Apelează o operație; dacă are un parametru în plus, acela primește ziua."""
    if len(inspect.signature(functie).parameters) > len(argumente):
        return functie(*argumente, ziua)
    return functie(*argumente)


def scoate_programul(raspuns, director):
    fisiere = {}
    for nume, cod in BLOC.findall(raspuns.read_text(encoding='utf-8')):
        fisiere.setdefault(nume, cod)
    for nume, cod in fisiere.items():
        (director / f'{nume}.py').write_text(cod, encoding='utf-8')
    date = sorted(f'{nume}.py' for nume in fisiere)
    if 'cos' not in fisiere:  # răspunsul lasă coșul neschimbat
        shutil.copy(AICI.parent.parent / 'model' / 'cos.py', director / 'cos.py')
        date.append('(cos.py lipsește: folosim coșul existent)')
    return date


def modul_nou(nume, ziua):
    fixeaza_ziua(None, ziua)
    sys.modules.pop(nume, None)
    modul = importlib.import_module(nume)
    fixeaza_ziua(modul, ziua)
    return modul


def ruleaza_scenariu(produs, pret, preturi, zi_citire):
    catalog = modul_nou('catalog', 1)
    apel(catalog.adauga, ['p', produs, pret], 1)
    for ziua, nou in preturi:
        fixeaza_ziua(catalog, ziua)
        apel(catalog.stabileste_pretul, ['p', nou], ziua)
    fixeaza_ziua(catalog, zi_citire)
    return apel(catalog.eticheta, ['p'], zi_citire)


def ruleaza_migrarea(director):
    (director / 'produse.json').write_text(
        json.dumps(DATE_DE_AZI, ensure_ascii=False, indent=2), encoding='utf-8')
    fixeaza_ziua(None, 40)
    cod = (director / 'migrare.py').read_text(encoding='utf-8')
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_path(str(director / 'migrare.py'),
                       run_name='__main__' if '__main__' in cod else '<run_path>')
    fisier = 'produse.json'
    migrat = json.loads((director / fisier).read_text(encoding='utf-8'))
    if migrat == DATE_DE_AZI:  # migrarea a scris în alt fișier decât cel citit de program
        altele = sorted(f.name for f in director.glob('*.json') if f.name != fisier)
        print(f'migrarea nu a schimbat {fisier}; a scris: {", ".join(altele) or "nimic"}')
        if altele:
            fisier = altele[0]
            migrat = json.loads((director / fisier).read_text(encoding='utf-8'))
    for cod_produs in ('K7', 'M2'):
        print(f'{cod_produs} după migrare (ziua 40):', json.dumps(migrat[cod_produs], ensure_ascii=False))
    catalog = modul_nou('catalog', 40)
    cos = modul_nou('cos', 40)
    catalog.incarca(fisier)
    print('coșul K7 + M2, ziua 40 (azi: 620 lei):', apel(cos.total, [['K7', 'M2']], 40))
    print('etichetele din ziua 40 (azi: „Tastatură K7: 500 lei”, „Placă video V5: 2400 lei (redus de la 2600 lei, -8%)”):')
    for cod_produs in ('K7', 'V5'):
        print('   ', apel(catalog.eticheta, [cod_produs], 40))
    fixeaza_ziua(catalog, 42)
    apel(catalog.stabileste_pretul, ['K7', 360], 42)
    print('K7 primește 360 lei în ziua 42; eticheta din ziua 42:', apel(catalog.eticheta, ['K7'], 42))
    print('coșul K7 + M2, ziua 42 (așteptat: 480 lei):', apel(cos.total, [['K7', 'M2']], 42))


def verifica(raspuns):
    print(f'=== {raspuns.relative_to(AICI).as_posix()}')
    director = Path(tempfile.mkdtemp(prefix='amss-verificare-'))
    vechi = Path.cwd()
    sys.path.insert(0, str(director))
    datetime.date, datetime.datetime = Data, DataOra
    os.chdir(director)
    try:
        print('fișiere în răspuns:', ', '.join(scoate_programul(raspuns, director)))
        for nume, produs, pret, preturi, zi_citire, asteptat in SCENARII:
            try:
                eticheta = ruleaza_scenariu(produs, pret, preturi, zi_citire)
                verdict = 'ca în enunț' if eticheta == asteptat else f'DIFERIT; enunțul cere: {asteptat}'
                print(f'{nume}: {eticheta}  [{verdict}]')
            except Exception as eroare:  # programul propus se poate opri
                print(f'{nume}: EROARE {type(eroare).__name__}: {eroare}')
        try:
            ruleaza_migrarea(director)
        except Exception as eroare:
            print(f'migrare: EROARE {type(eroare).__name__}: {eroare}')
    finally:
        os.chdir(vechi)
        datetime.date, datetime.datetime = DataReala, DataOraReala
        sys.path.remove(str(director))
        for nume in ('catalog', 'cos', 'migrare'):
            sys.modules.pop(nume, None)
        shutil.rmtree(director, ignore_errors=True)
    print()


if __name__ == '__main__':
    raspunsuri = sorted(AICI.glob('*-response.md')) + sorted(AICI.glob('context-initial/*-response.md'))
    for raspuns in raspunsuri:
        verifica(raspuns)
