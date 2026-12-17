"""Operația schimbă(a, t, b, u) din Cursul 12: regulile și pachetul primit.

Utilizare: python schimb.py > rezultate.txt
Nu are dependențe; ieșirea este aceeași la fiecare rulare. `schimba_reguli`
aplică R5 așa cum a fost convenită: schimbul este acceptat numai dacă a este în
t, b este în u, iar programul de după schimb respectă R2-R4. `schimba_pachet`
urmează, rând cu rând, pseudocodul pachetului primit de la asistentul AI
(captura `haiku45-delegare-05`, 8 decembrie 2026); pachetul a fost scris după
un mesaj de delegare din care lipsea R3 (intervenție).
"""
from itertools import product

PERSOANE = ['Ana', 'Bogdan', 'Carmen', 'Dan', 'Elena']
CU_DREPT = {'Ana', 'Bogdan', 'Elena'}
TURE = ['T1', 'T2', 'T3', 'T4']
PROGRAM = {'T1': {'Ana', 'Carmen'}, 'T2': {'Bogdan', 'Dan'},
           'T3': {'Ana', 'Elena'}, 'T4': {'Bogdan', 'Carmen'}}


def incalcari(program):
    """Regulile R2-R4 încălcate de un program, ca listă de texte."""
    gasite = []
    for t in TURE:
        if len(program[t]) != 2:
            gasite.append(f'R2 (efectiv): {t} are {len(program[t])}')
        if not CU_DREPT & program[t]:
            gasite.append(f'R3 (intervenție): {t}')
    for t, u in zip(TURE, TURE[1:]):
        for p in sorted(program[t] & program[u]):
            gasite.append(f'R4 (odihnă): {p} în {t} și {u}')
    return gasite


def copie(program):
    return {t: set(oameni) for t, oameni in program.items()}


def schimba_reguli(program, a, t, b, u):
    """R5, așa cum a fost convenită."""
    if a not in program[t] or b not in program[u]:
        return 'refuz', program
    nou = copie(program)
    if t != u:
        nou[t] = (program[t] - {a}) | {b}
        nou[u] = (program[u] - {b}) | {a}
    return ('refuz', program) if incalcari(nou) else ('acceptat', nou)


def schimba_pachet(program, a, t, b, u):
    """Pseudocodul pachetului primit, rândurile 1-12."""
    if a not in program[t] or b not in program[u]:        # 1
        return 'refuz', program                           # 2
    nou = copie(program)                                  # 3: starea salvată este `program`
    nou[t].discard(a)                                     # 4
    nou[u].discard(b)                                     # 5
    nou[u].add(a)                                         # 6
    nou[t].add(b)                                         # 7
    for p in PERSOANE:                                    # 8
        for x, y in zip(TURE, TURE[1:]):
            if p in nou[x] and p in nou[y]:               # 9
                return 'refuz', program                   # 10, 11
    return 'acceptat', nou                                # 12


def scrie(program):
    return '; '.join(f"{t}: {', '.join(sorted(program[t]))}" for t in TURE)


def arata(nume, a, t, b, u):
    r_reguli, _ = schimba_reguli(PROGRAM, a, t, b, u)
    r_pachet, dupa = schimba_pachet(PROGRAM, a, t, b, u)
    print(f'--- {nume}: schimbă({a}, {t}, {b}, {u})')
    print(f'după reguli: {r_reguli}; pachetul: {r_pachet}')
    if r_pachet == 'acceptat':
        print('programul după pachet:', scrie(dupa))
        print('reguli încălcate:', '; '.join(incalcari(dupa)) or 'niciuna')


if __name__ == '__main__':
    print('Programul inițial:', scrie(PROGRAM))
    print('Drept de intervenție:', ', '.join(sorted(CU_DREPT)))
    print('Reguli încălcate de programul inițial:', '; '.join(incalcari(PROGRAM)) or 'niciuna')
    print()
    print('=== Scenariile enunțului')
    arata('S1 (schimb acceptat)', 'Carmen', 'T1', 'Dan', 'T2')
    arata('S2 (ture consecutive)', 'Carmen', 'T1', 'Elena', 'T3')
    arata('S3 (fără drept de intervenție)', 'Bogdan', 'T2', 'Carmen', 'T1')
    arata('S4 (altă tură)', 'Dan', 'T1', 'Carmen', 'T2')
    arata('S5 (o singură persoană)', 'Ana', 'T1', 'Elena', 'T3')
    print()
    print('=== Exemplele de acceptare ale pachetului (toate „Acceptat” în pachet)')
    arata('exemplul 1', 'Carmen', 'T1', 'Bogdan', 'T2')
    arata('exemplul 2', 'Dan', 'T2', 'Elena', 'T3')
    arata('exemplul 3', 'Elena', 'T3', 'Dan', 'T2')
    arata('exemplul 4', 'Carmen', 'T4', 'Elena', 'T3')
    print()
    print('=== Toate cererile pe programul inițial')
    toate = list(product(PERSOANE, TURE, PERSOANE, TURE))
    schimbari_reguli, schimbari_pachet, gresite = [], [], []
    for a, t, b, u in toate:
        r_reguli, dupa_reguli = schimba_reguli(PROGRAM, a, t, b, u)
        r_pachet, dupa_pachet = schimba_pachet(PROGRAM, a, t, b, u)
        if r_reguli == 'acceptat' and dupa_reguli != PROGRAM:
            schimbari_reguli.append((a, t, b, u))
        if r_pachet == 'acceptat' and dupa_pachet != PROGRAM:
            schimbari_pachet.append((a, t, b, u))
            if incalcari(dupa_pachet):
                gresite.append((a, t, b, u, incalcari(dupa_pachet)))
        if r_reguli != r_pachet and not (r_pachet == 'acceptat' and incalcari(dupa_pachet)):
            print('DIFERENȚĂ fără regulă încălcată:', a, t, b, u, r_reguli, r_pachet)
    print(f'cereri posibile: {len(toate)} '
          f'({len(PERSOANE)} persoane x {len(TURE)} ture x {len(PERSOANE)} x {len(TURE)})')
    print(f'cereri acceptate care modifică programul, după reguli: {len(schimbari_reguli)}')
    print(f'cereri acceptate care modifică programul, în pachet: {len(schimbari_pachet)}')
    print(f'dintre ele, lasă un program care încalcă o regulă: {len(gresite)}')
    for a, t, b, u, de_ce in gresite:
        print(f'  schimbă({a}, {t}, {b}, {u}): {"; ".join(de_ce)}')
