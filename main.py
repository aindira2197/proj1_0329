balance = 500000  # boshlang‘ich balans

print("Balans:", balance)

amount = int(input("Yechmoqchi bo‘lgan summani kiriting: "))

if amount <= balance:
    balance -= amount
    print("Pul yechildi.")
else:
    print("Yetarli mablag‘ yo‘q.")

print("Yangi balans:", balance)
