import random
from datetime import date, time, datetime

print("welcome to petrol pump")

fuel = {
    "petrol": 96.24,
    "diesel": 90.34,
    "cng": 72.11
}


# user get the fuel price
def get_fuel_price(fuel_type):
    return fuel.get(fuel_type)


fuel_type = input("enter the fuel type =")
price_per_liter = get_fuel_price(fuel_type)
print(price_per_liter)


# total quantity of petrol to be filled
def fuel_quantity(quantity):
    return quantity * price_per_liter


quantity = float(input("please choose the total quantity of petrol to be fill = "))

quantitys = fuel_quantity(quantity)
print(quantitys)

total_amount = fuel_quantity(quantity)
print("total amount =", total_amount)

# apply discount
strt_time = time(7, 0, 0)
strt_time1 = time(10, 00, 00)
end_time = time(21, 45, 00)
end_time1 = time(23, 50, 00)


def discount(time):
    if time >= strt_time and time <= strt_time1:
        discounts = random.randint(5, 30)
        print("Discount is =", discounts, "%")
        discount = (discounts / 100) * total_amount
        final = total_amount - discount
        return final

    elif time >= end_time and time <= end_time1:
        discounts = random.randint(5, 15)
        print("Discount is =", discounts, "%")
        discount = discounts / 100 * total_amount
        final = total_amount - discount
        return final
    else:
        return "thre is no discount"


time = datetime.now().time()
discount = discount(time)
print(discount)

Bill = open("bill.txt", "a")


def reciept(fuel_type, price_per_liter, quantitys, total_amount):
    Bill.write(f"fuel_type = {fuel_type}" + "\n")
    Bill.write(f"price_per_liter = {price_per_liter}" + "\n")
    Bill.write(f"fuel quantity = {quantitys}" + "\n")
    Bill.write(f"total_amount = {total_amount}" + "\n")
    Bill.write("\n")


reciept(fuel_type, price_per_liter, quantitys, total_amount)