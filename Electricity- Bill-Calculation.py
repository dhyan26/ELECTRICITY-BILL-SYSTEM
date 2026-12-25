
print("    ELECTRICITY BILL SYSTEM")

while True:

    name = input("\nEnter Customer Name: ")

    # Input validation
    while True:
        try:
            units = float(input("Enter Electricity Units: "))

            if units < 0:
                print("Invalid Input! Units cannot be negative.")
            else:
                break

        except ValueError:
            print("Please enter a valid numeric value.")

    # Bill calculation using conditions
    if units <= 100:
        bill = units * 3

    elif units <= 200:
        bill = (100 * 3) + (units - 100) * 5

    elif units <= 300:
        bill = (100 * 3) + (100 * 5) + (units - 200) * 7

    else:
        bill = (100 * 3) + (100 * 5) + (100 * 7) + (units - 300) * 8

    # Fixed charge
    fixed_charge = 50

    total_bill = bill + fixed_charge

    # Display billing summary
    print("\n========== BILL SUMMARY ==========")
    print("Customer Name :", name)
    print("Units Consumed:", units)
    print("Energy Charge : Rs.", bill)
    print("Fixed Charge  : Rs.", fixed_charge)
    print("----------------------------------")
    print("Total Bill    : Rs.", total_bill)
    print("==================================")

    # Process multiple customers
    choice = input("\nDo you want to calculate another bill? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThank you for using Electricity Bill System!")
        break
