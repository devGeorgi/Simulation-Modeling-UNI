import random
import matplotlib.pyplot as plt

def throw_dice():
    return random.randint(1, 6)

def main():
    count = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
    count100 = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

    for _ in range(100):
        dice = throw_dice()
        count[dice] = count.get(dice, 0) + 1

    for _ in range(100_000):
        dice = throw_dice()
        count100[dice] = count100.get(dice, 0) + 1

    plt.bar(count.keys(), count.values())
    plt.title("Count of 100 throws")
    plt.xlabel("Dice")
    plt.ylabel("Count")
    plt.show()

    plt.bar(count100.keys(), count100.values())
    plt.title("Count of 100000 throws")
    plt.xlabel("Dice")
    plt.ylabel("Count")
    plt.show()


main()
