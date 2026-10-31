#Using procedure oriented programing

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk":0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 600,
    "milk": 400,
    "coffee": 100,
}

quarter = 0.25
dimes = 0.10
nickles = 0.05
pennies = 0.01
sum = 0
profit = 0


def report():
    print(f"Water : {resources["water"]}ml\nMilk : {resources["milk"]}ml\nCoffee : {resources["coffee"]}g\nProfit : {profit}")

def insert_coin(var_cost):
    '''This function checks the proper payment from the customer and also returns exam money'''
    print("\nPlease Insert Coin")
    inserted_quarter = int(input("Quarter: "))
    inserted_dimes = int(input("Dimes: "))
    inserted_nickles = int(input("Nickles: "))
    inserted_pennies = int(input("Pennies: "))
    sum = round(float(inserted_nickles * nickles + inserted_quarter * quarter + inserted_dimes * dimes + inserted_pennies * pennies))
    remaining_cost = round(sum - var_cost,2)
    if var_cost == sum:
        profit = sum
        print("Order placed successfully!\n")

    elif var_cost < sum:
            profit = sum
            print("Order placed successfully!")
            print(f"Collect your extra money ${remaining_cost}\n")

    else:
         print(f"Insufficient Money!! Deposited : ${sum}   Required : ${var_cost}\nReturning coins.")



def available_ingredients(var_w,var_m,var_c,var_cost):
    '''This function checks the availability of ingredients'''
    total_water = resources["water"] - var_w
    total_milk = resources["milk"] - var_m
    total_coffee = resources["coffee"] - var_c
    resources["water"] = total_water
    resources["milk"] = total_milk
    resources["coffee"] = total_coffee
    if 0 < total_water <= resources["water"] and 0 < total_milk <= resources["milk"] :
        insert_coin(var_cost)

    else:
        print("Sorry there is no available ingredients")
        global count
        count = 0


def ingredients(drink):
    '''This function show the ingredients and cost of the drink'''
    var_water = MENU[drink]["ingredients"]["water"]
    var_milk = MENU[drink]["ingredients"]["milk"]
    var_coffee = MENU[drink]["ingredients"]["coffee"]
    var_cost = MENU[drink]["cost"]
    print(f"The ingredients are:-\nWater:{var_water}ml\nMilk:{var_milk}ml\nCoffee:{var_coffee}g\nThe cost of your drink is ${var_cost}")
    available_ingredients(var_water,var_milk,var_coffee,var_cost)

count = 2
'''The starting of the functionality of code is from here'''
print("Welcome to the Coffee Machine!")
while count > 0 :       #The loop for frequently asking the customer about the drink
    drink = input(f"What do you want to drink?\nLatte   Espresso   Cappuccino   :    ").lower()
    if drink == "off":
            print("Switching off the Coffee Machine.")
            count = 0
    elif drink == "report":
            report()
            count = 0

    elif drink == "espresso":
            ingredients(drink)

    elif drink == "latte":
            ingredients(drink)

    elif drink == "cappuccino":
            ingredients(drink)

    else:
            print("Please pick a valid choice.")