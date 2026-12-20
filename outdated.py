months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date = input("Date: ").strip()

    try:
        if "/" in date:
            month, day, year = date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)

        elif "," in date:
            month_day, year = date.split(",")
            month_str, day = month_day.split()
            day = int(day)
            year = int(year.strip())

            if month_str in months:
                month = months.index(month_str) + 1
            else:
                continue
        else:
            continue

        if 1 <= month <= 12 and 1 <= day <= 31:
            print(f"{year:04}-{month:02}-{day:02}")
            break

    except ValueError:
        pass
