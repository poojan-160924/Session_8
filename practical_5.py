prices = [500, 0, 700, 400, 600, 300]
total = 0

for price in prices:
    if price == 0:
        continue


    total = total + price
    if total > 2000:
        break

print("Final total:", total)