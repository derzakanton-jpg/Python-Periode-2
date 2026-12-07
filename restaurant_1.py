
restaurant_name = "Anton's Restaurant"

menu = {
    "Pizza": 12.50,
    "Burger": 9.50,
    "Pasta": 11.00,
    "Salad": 7.50,
    "Fries": 4.00
}


def show_menu():
    print("\n--- MENU ---")

    for dish, price in menu.items():
        print(f"{dish}: €{price:.2f}")


def take_order():
    dish = input("\nWat wilt u bestellen? ")

    if dish in menu:
        print(f"U heeft {dish} besteld.")
        print(f"De prijs is €{menu[dish]:.2f}")
    else:
        print("Sorry, dit gerecht staat niet op het menu.")


def main():
    print(f"Welkom bij {restaurant_name}!")

    while True:
        print("\n--- HOOFDMENU ---")
        print("1. Toon het menu")
        print("2. Doe een bestelling")
        print("3. Rond de bestelling af")

        choice = input("Maak uw keuze: ")

        if choice == "1":
            show_menu()

        elif choice == "2":
            take_order()

        elif choice == "3":
            print("Bedankt voor uw bezoek!")
            break

        else:
            print("Ongeldige keuze. Probeer opnieuw.")


main()
