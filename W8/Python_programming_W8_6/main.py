from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def get_number(prompt: str, minimum: float = 0) -> float:
    """Ask the user for a number and validate it."""
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    left = get_number("- Left edge position: ")
    top = get_number("- Top edge position: ")
    side = get_number("- Side length: ", 0.01)
    fill_color = input("- Fill color: ").strip() or "none"
    stroke_color = input("- Stroke color: ").strip() or "black"

    PDwg.add(
        Rect(
            insert=(left, top),
            size=(side, side),
            fill=fill_color,
            stroke=stroke_color,
        )
    )
    print("Square added to drawing.\n")
    return None


def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    center_x = get_number("- Center X position: ")
    center_y = get_number("- Center Y position: ")
    radius = get_number("- Radius: ", 0.01)
    fill_color = input("- Fill color: ").strip() or "none"
    stroke_color = input("- Stroke color: ").strip() or "black"

    PDwg.add(
        Circle(
            center=(center_x, center_y),
            r=radius,
            fill=fill_color,
            stroke=stroke_color,
        )
    )
    print("Circle added to drawing.\n")
    return None


def saveSvg(PDwg: Drawing) -> None:
    filename = input("Insert filename: ").strip()

    if not filename:
        print("Filename cannot be empty. Nothing was saved.\n")
        return None

    if not filename.lower().endswith(".svg"):
        filename += ".svg"

    print(f'Saving file to "{filename}"')
    proceed = input("Proceed (y/n)?: ").strip().lower()

    if proceed == "y":
        try:
            PDwg.saveas(filename, pretty=True, indent=2)
            print("Vector saved successfully!\n")
        except OSError as error:
            print(f"Could not save the file: {error}\n")
    else:
        print("Saving cancelled.\n")

    return None


def main() -> None:
    print("Program starting.")
    Dwg = Drawing()

    while True:
        print("Options:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            drawSquare(Dwg)
        elif choice == "2":
            drawCircle(Dwg)
        elif choice == "3":
            saveSvg(Dwg)
        elif choice == "0":
            print("Exiting program.\n")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3 or 0.\n")

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
