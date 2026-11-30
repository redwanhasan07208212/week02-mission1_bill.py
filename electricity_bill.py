#Electricity bill calculation 
demand_charge = 50
vat_rate = 0.05
name = input("গ্রাহকের নাম লিখুন: ")
units = int(input("মোট ইউনিট লিখুন: "))

if units < 0:
    print("ইউনিট মাইনাস হতে পারে না")
else:
    if units<= 75:
        bill = units * 5
    elif units<=200:
        bill = (75*5)+(units-75)*7
    elif units <=300:
        bill = (75*5) + (125*7)+(units-200)*8
    else:
        bill = (75*5) + (125*7)+(100*8)+(units-300)*10


 # Calculate total bill
    total_bill = bill + demand_charge
    vat = total_bill*vat_rate
    final_bill = total_bill +  vat

#print the electricity bill receipt
    print(f"Name: {name}")
    print(f"Total Units Consumed: {units}")
    print(f"Electricity Charge: {bill:.2f}")
    print(f"Demand Charge: {demand_charge:.2f}")
    print(f"VAT: {vat:.2f}")
    print(f"Final Bill: {final_bill:.2f}")