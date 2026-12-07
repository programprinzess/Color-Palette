current_palettes = [] #stores all palettes created by user#
def show_menu(): #displays main menu options#
    print("Welcome to the Ultimate Color Palette Creator!")
    print()
    print("What would you like to do?")
    print("1. Manually Create a Palette")
    print("2. Auto Generate a Palette")
    print("3. View Current Palettes")
    print("4. Exit")

def main():
    show_menu()

    choice = input("Type number to choose an option: ")

    if choice == "1":
        create_palette()

    elif choice == "2":
        print("Color Generator Coming Soon!")

    elif choice == "3":
        print("Palette Viewer Coming Soon!")

    elif choice == "4":
        print("Thank you for using my program!")

    else:
        print("Invalid choice, please enter one of the number options above.")

def create_palette(): #allows user to create color palette#
    print("\nCreate your own color palette!")

    palette =[] #creates empty list for storing user's colors#

    color1 = input("Enter first color: ")
    color2 = input("Enter second color: ")
    color3 = input("Enter third color: ")
    color4 = input("Enter fourth color: ")
    color5 = input("Enter fifth color: ")

    palette.append(color1) #add color to each palette#
    palette.append(color2)
    palette.append(color3)
    palette.append(color4)
    palette.append(color5)

    current_palettes.append(palette) #saves palette to the palette list#

    print("\nNew Palette Created!")
    print(palette)

    print("\nWhat would you like to do next?") #Gives user option after creating palette
    print("1. Create Another Palette")
    print("2. Return to Main Menu")

    next_choice = input("Enter choice: ")

    if next_choice == "1":
        create_palette()

    elif next_choice == "2":
        main()

    else:
        print("Invalid choice, please choose a number option from above")


main()
