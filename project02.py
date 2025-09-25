print("Welcome to the tip calculator!\n")
total= float(input("What was the total bill? $\n"))

tip= int(input("How much tip would you like to give? 10, 12 or 15? \n"))

people= int(input("How many people to slipt the bill? \n"))

valor_cada = total / people
#print(valor_cada)
tip_real = tip / 100 * total
tip_cada = float(tip_real) / 5

TOTAL_cada = float(valor_cada) + tip_cada
valorTotal = round(TOTAL_cada, 2) #aproximar para duas casas decimais

print(f"Each person should pay: {valorTotal}")
print(f"Each person should pay: {TOTAL_cada:.2f}") #aproximar duas casas decimais

