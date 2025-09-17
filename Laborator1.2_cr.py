litere = ['A', 'B', 'C', 'D', 'E', 'F',
          'G', 'H', 'I', 'J', 'K', 'L',
          'M', 'N', 'O', 'P', 'Q', 'R',
          'S', 'T', 'U', 'V', 'W', 'X',
          'Y', 'Z']

def validare_cheie1():
    while True:
        try:
            k = int(input("Introdu cheia numerica (1-25): "))
            if 1 <= k <= 25:
                return k
            else:
                print("Cheia trebuie sa fie intre 1 si 25!")
        except ValueError:
            print("Introdu un numar valid!")

def validare_cheie2():
    while True:
        k2 = input("Introdu cheia text (minim 7 litere): ").upper()
        if len(k2) < 7:
            print("Cheia 2 trebuie sa aiba cel putin 7 litere!")
            continue
        if not all(ch in litere for ch in k2):
            print("Cheia 2 poate contine doar litere A-Z!")
            continue
        return k2

def cripteaza_alfabet(alfabet, cheia):
    rezultat = ""
    new_alfabet=list(cheia)+alfabet
    for ch in new_alfabet:
        if ch not in rezultat:
            rezultat+=ch
    return rezultat

def cripteaza(mesaj, k, litere):
    rezultat = ""
    mesaj = mesaj.upper().replace(" ", "")
    for ch in mesaj:
        if ch in litere:
            j = litere.index(ch)
            rezultat += litere[(j + k) % 26]
        else:
            return None
    return rezultat

def decripteaza(mesaj, k, litere):
    rezultat = ""
    mesaj = mesaj.upper().replace(" ", "")
    for ch in mesaj:
        if ch in litere:
            j = litere.index(ch)
            rezultat += litere[(j - k) % 26]
        else:
            return None
    return rezultat


alegere = ""
while alegere != "q":
    print("\nAlege ce va fi efectuat")
    print(" c - criptarea mesajului")
    print(" d - decriptarea mesajului")
    print(" q - inchiderea aplicatiei")

    alegere = input(">>> ").strip().lower()

    if alegere == "c":
        mesaj = input("Introdu mesajul: ")
        if mesaj is None:
            print("Eroare: mesajul poate contine doar litere A-Z sau a-z!")
            continue
        k1 = validare_cheie1()
        k2 = validare_cheie2()
        new_alfabet=list(cripteaza_alfabet(litere,k2))
        rezultat = cripteaza(mesaj, k1, new_alfabet)
        print("Mesajul criptat:", rezultat)

    elif alegere == "d":
        mesaj = input("Introdu mesajul criptat: ")
        if mesaj is None:
            print("Eroare: mesajul poate contine doar litere A-Z!")
            continue
        k1 = validare_cheie1()
        k2 = validare_cheie2()
        new_alfabet=list(cripteaza_alfabet(litere,k2))
        rezultat = decripteaza(mesaj, k1, new_alfabet)
        print("Mesajul decriptat:", rezultat)

    elif alegere == "q":
        print("Aplicatia a fost inchisa")
    else:
        print("Optiune invalida")
