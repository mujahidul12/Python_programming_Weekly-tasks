LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def cipherText(text: str) -> str:
    result = ""
    for character in text:
        if character in LOWER_ALPHABETS:
            index = LOWER_ALPHABETS.index(character)
            result += LOWER_ALPHABETS[(index + 13) % 26]
        elif character in UPPER_ALPHABETS:
            index = UPPER_ALPHABETS.index(character)
            result += UPPER_ALPHABETS[(index + 13) % 26]
        else:
            result += character
    return result


def collectRows() -> str:
    print("\nCollecting plain text rows for ciphering.")
    rows = []
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        rows.append(cipherText(row))
    return "\n".join(rows)


def displayCipheredText(ciphered_text: str) -> None:
    print("\n#### Ciphered text ####")
    if ciphered_text:
        print(ciphered_text)
    print("\n#### Ciphered text ####")


def saveCipheredText(ciphered_text: str, filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        if ciphered_text:
            file.write(ciphered_text + "\n")


def main() -> None:
    print("Program starting.")
    ciphered_text = collectRows()

    choice = input("Choose action (show/save): ").strip().lower()
    if choice == "show":
        displayCipheredText(ciphered_text)
    elif choice == "save":
        filename = input("Insert filename to save: ")
        try:
            saveCipheredText(ciphered_text, filename)
            print("Ciphered text saved!")
        except OSError:
            print("Could not save the file.")
    else:
        print("Invalid choice.")

    print("Program ending.")


if __name__ == "__main__":
    main()
