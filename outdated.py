def main():
    # List of months in string format
    months = [
        "January", "February", "March", "April", "May", "June", "July", "August", "September",
        "October", "November", "December"
    ]

    while True:
        # Prompt for user input
        date_input = input("Enter a date: ").strip()

        # Try MM/DD/YYYY format
        try:
            month, day, year = date_input.split('/')
            month = int(month)
            day = int(day)
            year = int(year)
            # Validate if month and day are correct numbers
            if 1 <= month <= 12 and 1 <= day <= 31:
                # Print date in YYYY-MM-DD format with leading zeros for single digits
                print(f"{year:04d}-{month:02d}-{day:02d}")
                break
        except ValueError:
            pass  # If split fails or conversion fails, continue to next check

        # Try Month Day, Year format (e.g., September 8, 1636)
        try:
            month_name, day_year = date_input.split(' ', 1)
            day, year = day_year.split(',')
            month_name = month_name.capitalize()  # Ensure correct capitalization
            month = months.index(month_name) + 1
            day = int(day)
            year = int(year)
            # Validate if month is valid and day is in range
            if 1 <= month <= 12 and 1 <= day <= 31:
                # Print date in YYYY-MM-DD format
                print(f"{year:04d}-{month:02d}-{day:02d}")
                break
        except (ValueError, IndexError):
            pass  # If any error happens, continue prompting

        # If we reached here, the input was invalid
        print("Invalid date format. Please try again.")


if __name__ == "__main__":
    main()