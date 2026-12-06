from dataclasses import dataclass


@dataclass
class TIMESTAMP:
    weekday: str
    hour: str
    consumption: float
    price: float


@dataclass
class DAY_USAGE:
    weekday: str
    usage: float
    cost: float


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

        print("Analysing timestamps.")

        weekdays = [
            "Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturnday", "Sunday"
        ]
        Analysis: list[DAY_USAGE] = []

        for weekday in weekdays:
            daily_usage = 0.0
            daily_cost = 0.0

            for timestamp in Timestamps:
                if timestamp.weekday == weekday:
                    daily_usage += timestamp.consumption
                    daily_cost += timestamp.consumption * timestamp.price

            day_result = DAY_USAGE(weekday, daily_usage, daily_cost)
            Analysis.append(day_result)

        Results: list[str] = []
        for day in Analysis:
            Results.append(
                f" - {day.weekday} usage {day.usage:.2f} kWh, "
                f"cost {day.cost:.2f} €"
            )

        print("Displaying results.")
        print("### Electricity consumption summary ###")
        for result in Results:
            print(result)

    except FileNotFoundError:
        print(f'File "{filename}" was not found.')

    print("Program ending.")


if __name__ == "__main__":
    main()
