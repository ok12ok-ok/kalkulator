def izracunaj_izraz(izraz):
    """Izračunava matematički string i vraća rezultat ili grešku."""
    try:
        # eval() pretvara tekst "2+2" u broj 4
        rezultat = eval(izraz)
        return str(rezultat)
    except ZeroDivisionError:
        return "Greška (0)"
    except Exception:
        return "Greška"