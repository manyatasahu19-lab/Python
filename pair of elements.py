class PairElements:

    def find_pair(self, numbers, target):
        positions = {}

        for index, number in enumerate(numbers):
            remaining = target - number

            if remaining in positions:
                return (positions[remaining], index)

            positions[number] = index


numbers = (10, 20, 30, 40, 50, 60, 70)

value = int(input("Enter the sum you want to find: "))

result = PairElements().find_pair(numbers, value)

if result:
    print("Index 1 =", result[0])
    print("Index 2 =", result[1])
else:
    print("No matching pair found")