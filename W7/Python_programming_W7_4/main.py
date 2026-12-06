from dataclasses import dataclass


@dataclass
class TIMESTAMP:
    weekday: str
    hour: str
    consumption: float
    price: float


def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    print(f'Reading file "{filename}".')

    Timestamps: list[TIMESTAMP] = []

    try:
        with open(filename, "r", encoding="utf-8-sig") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                fields = line.split(";")
                if fields[0] == "Weekday":
                    continue

                if len(fields) == 4:
                    timestamp = TIMESTAMP(
                        fields[0],
                        fields[1],
                        float(fields[2]),
                        float(fields[3])
                    )
                    Timestamps.append(timestamp)

        print("Electricity usage:")
        for timestamp in Timestamps:
            total_cost = timestamp.consumption * timestamp.price
            print(
                f" - {timestamp.weekday} {timestamp.hour}:00, "
                f"price {timestamp.price:.2f}, "
                f"consumption {timestamp.consumption:.2f} kWh, "
                f"total {total_cost:.2f} €"
            )

    except FileNotFoundError:
        print(f'File "{filename}" was not found.')

    print("Program ending.")


if __name__ == "__main__":
    main()
