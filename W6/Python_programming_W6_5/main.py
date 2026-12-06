SEPARATOR = ";"

def readValues(filename: str) -> str:
    values = ""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            value = line.strip()
            if value:
                if values:
                    values += SEPARATOR
                values += value
    return values


def analyseNumbers(values: str) -> str:
    numbers = [int(value) for value in values.split(SEPARATOR) if value]
    count = len(numbers)
    total = sum(numbers)
    greatest = max(numbers)
    average = total / count
    return f"{count}{SEPARATOR}{total}{SEPARATOR}{greatest}{SEPARATOR}{average:.2f}"


def displayResults(filename: str, results: str) -> None:
    print(f'File "{filename}" results:')
    print("Count;Sum;Greatest;Average")
    print(results)


def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ")

    print("#### Number analysis - START ####")
    try:
        values = readValues(filename)
        if not values:
            print("The file does not contain any numbers.")
        else:
            results = analyseNumbers(values)
            displayResults(filename, results)
    except FileNotFoundError:
        print("File not found.")
    except ValueError:
        print("The file contains an invalid number.")

    print("\n#### Number analysis - END ####")
    print("Program ending.")


if __name__ == "__main__":
    main()
