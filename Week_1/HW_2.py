"""2. Weekly sales (loops) 
For the list below, find the total, the average, the number of days
above Rs 4,000 and the best day number. Use a loop, without
sum() or max(). sales = [2500, 4800, 5200, 3100, 6900, 2900, 4400]"""

sales = [2500, 4800, 5200, 3100, 6900, 2900, 4400]

total = 0
good_days = 0
best_sale = sales[0]
best_day = 1

for sale in range(len(sales)):
    total += sales[sale]

    if sales[sale] > 4000:
        good_days += 1

    if sales[sale] > best_sale:
        best_sale = sales[sale]
        best_day = sale + 1

average = total / len(sales)
print("Total Sales: ", total)
print("Average Sales: ", average)
print("Day above Rs. 4000: ", good_days)
print("Best Day Number: ", best_day)
print("Highest Sale: ", best_sale)

