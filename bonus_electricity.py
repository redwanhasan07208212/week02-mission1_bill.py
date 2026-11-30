demand_charge = 50
vat_rate = 0.05
name = input("গ্রাহকের নাম লিখুন: ")
units = int(input("মোট ইউনিট লিখুন: "))

if units < 0:
    print("ইউনিট মাইনাস হতে পারে না")
else:
    # calculate the sub total for each unit range
    sub_Total1 = 0
    sub_Total2 = 0
    sub_Total3 = 0
    sub_Total4 = 0
    if units <= 75:
        sub_Total1 = units
    elif units <= 200:
        sub_Total1 = 75
        sub_Total2 = units - 75
    elif units <= 300:
        sub_Total1 = 75
        sub_Total2 = 125
        sub_Total3 = units - 200
    else:
        sub_Total1 = 75
        sub_Total2 = 125
        sub_Total3 = 100
        sub_Total4 = units - 300

    # Calculate electricity charge based on bill
    consumer1 = sub_Total1 * 5
    consumer2 = sub_Total2 * 7
    consumer3 = sub_Total3 * 8
    consumer4 = sub_Total4 * 10

    total_charge = consumer1 + consumer2 + consumer3 + consumer4
    total_bill = total_charge + demand_charge
    vat = total_bill * vat_rate
    final_bill = total_bill + vat

    print("\n========== বিদ্যুৎ বিল ==========")
    print(f"গ্রাহক: {name}")
    print(f"মোট ইউনিট: {units}")
    print("--------------------------------")

    if sub_Total1 > 0:
        print(f"১–৭৫ ইউনিট: {sub_Total1} × 5 = ৳{consumer1:.2f}")
    if sub_Total2 > 0:
        print(f"৭৬–২০০ ইউনিট: {sub_Total2} × 7 = ৳{consumer2:.2f}")
    if sub_Total3 > 0:
        print(f"২০১–৩০০ ইউনিট: {sub_Total3} × 8 = ৳{consumer3:.2f}")
    if sub_Total4 > 0:
        print(f"৩০০ ইউনিটের বেশি: {sub_Total4} × 10 = ৳{consumer4:.2f}")

    print("--------------------------------")
    print(f"ডিমান্ড চার্জ: ৳{demand_charge:.2f}")
    print(f"মোট বিদ্যুৎ খরচ: ৳{total_charge:.2f}")
    print(f"ভ্যাট (৫%): ৳{vat:.2f}")
    print("--------------------------------")
    print(f"চূড়ান্ত বিল: ৳{final_bill:.2f}")