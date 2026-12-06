def main() -> None:
    print("Program starting.")

    try:
        red = int(input("Insert red: "))
        green = int(input("Insert green: "))
        blue = int(input("Insert blue: "))

        if not all(0 <= value <= 255 for value in (red, green, blue)):
            raise ValueError

        print("RGB Details:")
        print("- Red", red)
        print("- Green", green)
        print("- Blue", blue)
        print("- Hex #{:02x}{:02x}{:02x}".format(red, green, blue))
        print("- R-byte(base-2): {:08b}".format(red))
        print("- G-byte(base-2): {:08b}".format(green))
        print("- B-byte(base-2): {:08b}".format(blue))

    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")


if __name__ == "__main__":
    main()
