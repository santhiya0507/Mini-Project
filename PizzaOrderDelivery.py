print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill_small = 15
bill_medium = 20
bill_large = 25
if size == "S":
    if pepperoni == "Y":
        ppr = bill_small+2
        if extra_cheese=="Y":
            ec=ppr+1
            print(f"Your final bill is: ${ec}.")
        else:
            print(f"Your final bill is: ${ppr}.")
    else:
       if extra_cheese=="Y":
           excwp=bill_small+1
           print(f"Your final bill is: ${excwp}.")
       else:
          print(f"Your final bill is: ${bill_small}.")
elif size == "M":
    if pepperoni == "Y":
        ppr = bill_medium+3
        if extra_cheese=="Y":
            ec=ppr+1
            print(f"Your final bill is: ${ec}.")
        else:
            print(f"Your final bill is: ${ppr}.")
    else:
       if extra_cheese=="Y":
           excwp=bill_medium+1
           print(f"your final bill is: ${excwp}.")
       else:
          print(f"Your final bill is: ${bill_medium}.")
else:
    if pepperoni == "Y":
        ppr = bill_large+3
        if extra_cheese=="Y":
            ec=ppr+1
            print(f"Your final bill is: ${ec}.")
        else:
            print(f"Your final bill is: ${ppr}.")
    else:
       if extra_cheese=="Y":
           excwp=bill_large+1
           print(f"your final bill is: ${excwp}.")
       else:
          print(f"Your final bill is: ${bill_large}.")
