print("Welcome!!!")
current_scale = input("What is your current temperature scale? (C/ F/ K): ")
goal_scale = input("What temperature scale do you want to change? (C/ F/ K): ")
current_number = int(input("Enter the degree: "))
if current_scale == "C":
    if goal_scale == "F":
        print(f"Temperature scale of Celcius converted to Fahrenheit: {current_number*9/5+32}")
    elif goal_scale == "K":
        print(f"Temperature scale of Celcius converted to Kelvin: {current_number + 273.15}")   
    else:
        print("Something went wrong!")    
elif current_scale == "F":
    if goal_scale == "C":
        print(f"Temperature scale of Fahrenheit converted to Celcius: {(current_number-32)*5/9}")  
    elif goal_scale == "K":
        print(f"Temperature scale of Fahrenheit converted to Kelvin: {(current_number-32)*5/9+273.15}") 
    else:
        print("Something went wrong!")    
elif current_scale == "K":
    if goal_scale == "C":
        print(f"Temperature scale of Kelvin converted to Celcius: {current_number - 273.15}")
    elif goal_scale == "F":
        print(f"Temperatre scale of Kelvin converted to Fahrenheit: {(current_number-273.15)*9/5+32}")
    else:
        print("Something went wrong!")
else:
    print("Something went wrong!")                        



