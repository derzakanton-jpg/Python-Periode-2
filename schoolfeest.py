
# Schoolfeest beheren

aanmeldingen = set()
playlist = []
status = {}


def menu():
    print("\n===== SCHOOLFEEST =====")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg muziek toe")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


def registreer_aanmeldingen():
    namen = input("Voer namen in (gescheiden door komma's): ")

    for naam in namen.split(","):
        naam = naam.strip()

        if naam == "":
            continue

        if naam in aanmeldingen:
            print(naam, "is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld!")


def bekijk_aanmeldingen():
    print("\n--- Aanmeldingen ---")

    if len(aanmeldingen) == 0:
        print("Er zijn nog geen aanmeldingen.")
    else:
        for naam in sorted(aanmeldingen):
            print(naam)


def voeg_muziek_toe():
    titel = input("Naam van het nummer: ")
    artiest = input("Naam van de artiest: ")

    playlist.append((artiest, titel))

    print("Nummer toegevoegd!")


def bekijk_playlist():
    print("\n--- Playlist ---")

    if len(playlist) == 0:
        print("De playlist is leeg.")
    else:
        for artiest, titel in playlist:
            print(titel, "-", artiest)


def verwerk_betaling():
    naam = input("Voor wie is er betaald? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print("Betaling verwerkt voor", naam)
    else:
        print("Deze persoon is niet aangemeld.")


def verwerk_aanwezigheid():
    naam = input("Wie is aangekomen op het feest? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print(naam, "is aanwezig!")
    else:
        print("Deze persoon is niet aangemeld.")


def bekijk_status():
    naam = input("Van welke persoon wil je de status zien? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]

        print("\n--- Status van", naam, "---")
        print("Aangemeld: Ja")
        print("Betaald:", "Ja" if betaald else "Nee")
        print("Aanwezig:", "Ja" if aanwezig else "Nee")
    else:
        print(naam, "is niet aangemeld.")


# Hoofdprogramma

while True:
    menu()

    keuze = input("Kies een optie: ")

    match keuze:
        case "1":
            registreer_aanmeldingen()
        case "2":
            bekijk_aanmeldingen()
        case "3":
            voeg_muziek_toe()
        case "4":
            bekijk_playlist()
        case "5":
            verwerk_betaling()
        case "6":
            verwerk_aanwezigheid()
        case "7":
            bekijk_status()
        case "8":
            print("Het programma wordt afgesloten.")
            break
        case _:
            print("Ongeldige keuze!")
