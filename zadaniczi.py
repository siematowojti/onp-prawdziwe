
OPERATORY = ("+", "-", "*", "/")


def blad(tekst):
    print("Blad:", tekst)
    return None


def podziel(wyr):
    lista, i = [], 0

    while i < len(wyr):
        znak = wyr[i]

        if znak == " ":
            i += 1
            continue

        if znak.isdigit() or znak == "." or (znak == "-" and (
            not lista or lista[-1] in OPERATORY + ("(",)
        )):
            start = i
            if znak == "-":
                i += 1

            while i < len(wyr) and (wyr[i].isdigit() or wyr[i] == "."):
                i += 1

            tekst = wyr[start:i]

            if tekst in ("-", ".", "-.") or tekst.count(".") > 1:
                return blad("Niepoprawna liczba")

            if lista and (isinstance(lista[-1], (int, float)) or lista[-1] == ")"):
                return blad("Brak operatora")

            lista.append(float(tekst) if "." in tekst else int(tekst))
            continue

        if znak in OPERATORY:
            if not lista or lista[-1] in OPERATORY + ("(",):
                return blad("Niepoprawne uzycie operatora")
            lista.append(znak)

        elif znak == "(":
            if lista and (isinstance(lista[-1], (int, float)) or lista[-1] == ")"):
                return blad("Brak operatora przed nawiasem")
            lista.append(znak)

        elif znak == ")":
            if not lista or lista[-1] in OPERATORY + ("(",):
                return blad("Niepoprawny nawias")
            lista.append(znak)

        else:
            return blad("Nieznany znak: " + znak)

        i += 1

    if not lista:
        return blad("Puste wyrazenie")
    if lista[-1] in OPERATORY + ("(",):
        return blad("Niepoprawny koniec wyrazenia")

    return lista


def onp(lista):
    priorytet = {"+": 1, "-": 1, "*": 2, "/": 2}
    wynik, stos = [], []

    for znak in lista:
        if isinstance(znak, (int, float)):
            wynik.append(znak)

        elif znak == "(":
            stos.append(znak)

        elif znak == ")":
            while stos and stos[-1] != "(":
                wynik.append(stos.pop())

            if not stos:
                return blad("Niezgodne nawiasy")

            stos.pop()

        else:
            while stos and stos[-1] in priorytet and priorytet[stos[-1]] >= priorytet[znak]:
                wynik.append(stos.pop())

            stos.append(znak)

    while stos:
        if stos[-1] == "(":
            return blad("Niezgodne nawiasy")
        wynik.append(stos.pop())

    return wynik


def oblicz(lista):
    stos = []

    for znak in lista:
        if isinstance(znak, (int, float)):
            stos.append(znak)
        else:
            if len(stos) < 2:
                return blad("Za malo liczb na stosie")

            b, a = stos.pop(), stos.pop()

            if znak == "/" and b == 0:
                return blad("Nie mozna dzielic przez zero")

            if znak == "+":
                stos.append(a + b)
            elif znak == "-":
                stos.append(a - b)
            elif znak == "*":
                stos.append(a * b)
            elif znak == "/":
                stos.append(a / b)

    return stos[0] if len(stos) == 1 else blad("Niepoprawne wyrazenie")


print("Kalkulator ONP (wpisz 'koniec', aby zakonczyc)")
print("-" * 45)

while True:
    wyr = input("Podaj wyrazenie: ").strip()

    if wyr.lower() == "koniec":
        print("Koniec.")
        break

    elementy = podziel(wyr)
    postac = onp(elementy) if elementy is not None else None
    wynik = oblicz(postac) if postac is not None else None

    if wynik is not None:
        print("ONP:", " ".join(map(str, postac)))
        print("Wynik:", wynik)

    print("-" * 45)
