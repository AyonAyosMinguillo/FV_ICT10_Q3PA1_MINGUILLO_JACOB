from pyscript import document #type: ignore

try:
    # Ask for price and quantity, then convert them
    price = float(input("Enter the price of one item: "))
    quantity = int(input("Enter the quantity: "))

    # Check if quantity is 0 or less
    if quantity <= 0:
        result = "Quantity must be at least 1."
    else:
        # this just computes the total price
        total = price * quantity

        # then the system will check the total value and apply a discount if applicable
        if total >= 200:
            total = total - (total * 0.10)  # this gives a 10% discount if the total is more than or equal to the value of 200!
        elif total >= 100:
            total = total - (total * 0.05)  # this gives a 5% discount if the total is between 100 and 200
        else:
            pass  # if the value is less than the provided numbers say it is around 67, it will skip this phase and just give the total value without any discount.

        # rounds of the final rpice to 2 decimal places and formats it into a string to be displayed on the webpage and console.
        result = f"Final Total: {round(total, 2)}"

except:
    # Runs if float() or int() fails because the user has provided non-numerical values the system does not understand.
    result = "Please enter numbers only."

# Display output in console and webpage
print(result)
document.querySelector("#output1").innerText = result

