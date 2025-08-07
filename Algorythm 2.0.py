numbers = [0,1,0]
sums = []
counter = 0



x = " ".join(str(n) for n in numbers)

print(x.center(150))

while counter < 7:

    for i in range(len(numbers) - 1):
        pair_sum = numbers[i] + numbers[i + 1]
        sums.append(pair_sum)


    numbers = sums.copy()

    sums.clear()


    x = " ".join(str(n) for n in numbers)

    print(x.center(150))

    numbers.insert(0, 0)

    numbers.append(0)

    counter += 1






