# Compound Interest Calculator using while loop

principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (%): "))
time = int(input("Enter time (in years): "))

year = 1
amount = principal

while year <= time:
    amount = amount + (amount * rate / 100)
    print(f"After year {year}, amount = {amount:.2f}")
    year += 1

print("\nFinal Amount:", round(amount, 2))
print("Compound Interest:", round(amount - principal, 2))
