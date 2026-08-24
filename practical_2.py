steps = [8000, 9500, 11000, 9000, 12000, 10500, 13000]
i = 0
while i < len(steps):
    if steps[i] > 10000:
        print("First day above 10,000 steps:", i + 1)
        break
    i = i + 1