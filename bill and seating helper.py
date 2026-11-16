def calculate_bill(food_price, drinks_price, tax):
    total = food_price + drinks_price
    tax_amount = total * tax / 100
    final_bill = total + tax_amount

    print("\n----- RESTAURANT BILL -----")
    print("Food Price: Rs.", food_price)
    print("Drinks Price: Rs.", drinks_price)
    print("Tax:", tax, "%")
    print("Tax Amount: Rs.", tax_amount)
    print("Final Bill: Rs.", final_bill)
def seating_arrangements(people):
    """Calculate the number of ways people can sit in a row."""
    if people == 0 or people == 1:
        return 1
    return people * seating_arrangements(people - 1)
print("WELCOME TO BILL & SEATING HELPER")
calculate_bill(1200, 300, 5)
print("\n----- FUNCTION DOCUMENTATION -----")
print(seating_arrangements.__doc__)
people = 4
ways = seating_arrangements(people)
print("\n----- SEATING ARRANGEMENTS -----")
print("Number of people:", people)
print("Possible arrangements:", ways)