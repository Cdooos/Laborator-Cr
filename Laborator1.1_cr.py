litere = ['A', 'B', 'C', 'D', 'E', 'F',
          'G', 'H', 'I', 'J', 'K', 'L',
          'M', 'N', 'O', 'P', 'Q', 'R',
          'S', 'T', 'U', 'V', 'W', 'X',
          'Y', 'Z']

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

def citeste_cheia():
    while True:
        try:
            k = int(input("Introdu cheia (1-25): "))
            if 1 <= k <= 25:
                return k
            else:
                print("Cheia trebuie sa fie intre 1 si 25!")
        except ValueError:
            print("Introdu un numar valid!")

alegere = ""
while alegere != "q":
    print("\nAlege ce va fi efectuat")
    print(" c - criptarea mesajului")
    print(" d - decriptarea mesajului")
    print(" q - inchiderea aplicatiei")

    alegere = input(">>> ").strip().lower()

    if alegere == "c":
        mesaj = input("Introdu mesajul: ")
        k = citeste_cheia()
        rezultat = cripteaza(mesaj, k, litere)
        if rezultat:
            print("Mesajul criptat:", rezultat)
        else:
            print("Eroare: mesajul poate contine doar litere A-Z sau a-z!")

    elif alegere == "d":
        mesaj = input("Introdu mesajul criptat: ")
        k = citeste_cheia()
        rezultat = decripteaza(mesaj, k, litere)
        if rezultat:
            print("Mesajul decriptat:", rezultat)
        else:
            print("Eroare: mesajul poate contine doar litere A-Z sau a-z!")

    elif alegere == "q":
        print("Aplicatia a fost inchisa")

    else:
        print("Optiune invalida")
