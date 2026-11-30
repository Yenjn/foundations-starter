#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def get_seating_info():  # no input, returns 2 integers
    """Ask the user for the number of rows and seats in each row."""
    rows = int(input("Enter the number of rows: "))
    seats_per_row = int(input("Enter the number of seats in each row: "))
    return rows, seats_per_row


def print_seating_chart(rows, seats_per_row):  # 2 integer inputs, no outputs
    """Use nested loops to print a labeled classroom seating chart."""
    for row in range(1, rows + 1):
        for seat in range(1, seats_per_row + 1):
            print(f"R{row}S{seat}", end=" ")
        print()


def main():
    """Get the seating information and print the seating chart."""
    rows, seats_per_row = get_seating_info()
    print("\nClassroom Seating Chart:")
    print_seating_chart(rows, seats_per_row)


#DO NOT MODIFY ANYTHING BELOW THIS LINE:
#_______________________________________

if __name__ == "__main__":
    main()