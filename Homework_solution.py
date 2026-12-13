#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def get_seating_info():  # no input, returns 2 integers
    """Ask the user for the number of rows and seats in each row."""
    
    # Get the number of rows and check that it is positive.
    rows = int(input("Enter the number of rows: "))
    
    while rows <= 0:
        print("Please enter a positive number.")
        rows = int(input("Enter the number of rows: "))

    # Get the number of seats in each row and check that it is positive.
    seats_per_row = int(input("Enter the number of seats in each row: "))
    
    while seats_per_row <= 0:
        print("Please enter a positive number.")
        seats_per_row = int(input("Enter the number of seats in each row: "))

    return rows, seats_per_row


def print_seating_chart(rows, seats_per_row):  # 2 integer inputs, no outputs
    """Use nested loops to print a labeled classroom seating chart."""
    
    print("\nClassroom Seating Chart:")

    # The outer loop controls the rows.
    for row in range(1, rows + 1):
        print("Row", row, ":", end=" ")

        # The inner loop controls the seats in the current row.
        for seat in range(1, seats_per_row + 1):
            print(f"R{row}S{seat}", end=" ")

        # Move to the next line after finishing one row.
        print()


def main():
    """Get seating information and display the completed seating chart."""
    
    # Get the number of rows and seats from the user.
    rows, seats_per_row = get_seating_info()

    # Generate and display the seating chart.
    print_seating_chart(rows, seats_per_row)

    # Calculate and display the total number of seats.
    total_seats = rows * seats_per_row
    print("\nTotal number of seats:", total_seats)


#DO NOT MODIFY ANYTHING BELOW THIS LINE:
#_______________________________________

if __name__ == "__main__":
    main()