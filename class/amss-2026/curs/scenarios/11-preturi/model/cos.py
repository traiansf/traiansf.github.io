import catalog


def total(coduri):
    return sum(catalog.produse[cod]['pret'] for cod in coduri)
