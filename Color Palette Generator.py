current_palettes = [] #stores all palettes created by user#

color_wheel = [ #stores the colors in order according to color wheel#
    "Red",
    "Red-Orange",
    "Orange",
    "Yellow-Orange",
    "Yellow",
    "Yellow-Green",
    "Green",
    "Blue-Green",
    "Blue",
    "Blue-Violet",
    "Violet",
    "Red-Violet"
]
def show_menu(): #displays main menu options#
    print("Welcome to the Ultimate Color Palette Creator!")
    print()
    print("What would you like to do?")
    print("1. Manually Create a Palette")
    print("2. Auto Generate a Palette")
    print("3. View Current Palettes")
    print("4. Exit")

def main():
    while True:
        show_menu()

        choice = input("Type number to choose an option: ")#prompts user to input choice#

        if choice == "1":
            create_palette()

        elif choice == "2":
            generate_palette()

        elif choice == "3":
            view_palettes()

        elif choice == "4":
            print("Thank you for using my program!")
            break

        else:
            print("Invalid choice, please enter one of the number options above.")

def create_palette(): #create palette function, allows user to create color palette#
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


def view_palettes(): #Allows user to view created palettes#
    print("\nSaved Palettes:")

    if len(current_palettes) ==0: #Shows the saved palettes#
        print("No palettes available")

    else:
        for i in range(len(current_palettes)):
            print("\nPalette", i + 1)
            print(current_palettes[i])

    print("\nReturning to main menu") #Goes back to the main menu#
    main()

def generate_palette(): #allows generation of palettes based on color theory#

    print("\nColor Theory Palette Generator")
    print("Choose starting color:")

    for i in range(len(color_wheel)): #displays numbered color options from top color wheel list#
        print(i+1, color_wheel[i])

    choice = int(input("Enter number associated with desired starting color from above: "))

    starting_color = color_wheel[choice - 1] #grabs color from the list and assigns it

    print("Starting Color is:", starting_color)

    print("\nChoose Color Theory Combination:") #Let's user choose color theory rule
    print("1. Complementary")
    print("2. Analogous")
    print("3. Triadic")

    style = input("Enter your number for your choice: ")

    position = color_wheel.index(starting_color) #finds position of starting color on list

    if style == "1": #creates complimentary palette#
        palette = [
            starting_color,
            color_wheel[(position + 6)%12]
        ]
        print("\nYour Complementary Palette:")

    elif style=="2": #Creates analogous palette#
        palette = [
            color_wheel[(position - 1)%12],
            starting_color,
            color_wheel[(position + 1)%12]
        ]
        print("\nYour Analogous Palette:")

    elif style == "3": #Creates triadic palette#
        palette = [
            starting_color,
            color_wheel[(position + 4) % 12],
            color_wheel[(position + 8) % 12]
        ]
        print("\nYour Triadic Palette:")

    else:
        print("Invalid Choice")
        return

    print(palette) #displays generated palette#

    current_palettes.append(palette) #saves palette to palette list#

    print("\nWhat would you like to do next?")
    print("1. Generate Another Palette")
    print("2. Return to Main Menu")

    next_choice = input("Enter number choice: ")

    if next_choice =="1":
        generate_palette()
    elif next_choice == "2":
        main()
    else:
        print("Invalid choice")

    


    
    


    

main()
