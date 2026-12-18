dis = float(input("Enter distance: "))
unit = input("Is your distance in kilometer or mile (km/m): ")

if unit == 'kilometer' or unit == 'km' :
    miles = dis * 0.621371
    unit = 'm'
    print(f"{dis} km in miles is {miles} {unit}")

elif unit == 'mile' or unit == 'm':
    kilometers = dis / 0.621371
    unit = 'km'
    print(f"{dis} m in kilometer is {kilometers} {unit}")

else:
    print(f"{unit} is invaild")