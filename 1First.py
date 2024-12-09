import random
import matplotlib.pyplot as plt

# Function to simulate dice roll
def throw_dice():
    return random.randint(1, 6)

# Function to plot dice counts
def plot_dice_counts(counts, title, xlabel, ylabel):
    plt.bar(counts.keys(), counts.values(), color='skyblue')
    plt.title(title, fontsize=14)
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.xticks(list(counts.keys()))  # Ensure x-axis shows the dice values (1-6)
    plt.grid(True, axis='y', linestyle='--', alpha=0.7)  # Add a grid for better readability
    plt.tight_layout()
    plt.show()

# Main function to run the dice simulation
def dice_simulation():
    # Dictionaries to store the counts of dice rolls
    count_100 = {i: 0 for i in range(1, 7)}
    count_100000 = {i: 0 for i in range(1, 7)}

    # Roll the dice 100 times and count occurrences
    for _ in range(100):
        dice = throw_dice()
        count_100[dice] += 1

    # Roll the dice 100,000 times and count occurrences
    for _ in range(100_000):
        dice = throw_dice()
        count_100000[dice] += 1

    # Plot results for 100 dice throws
    plot_dice_counts(
        count_100,
        title="Dice Roll Distribution (100 Rolls)",
        xlabel="Dice Value",
        ylabel="Count"
    )

    # Plot results for 100,000 dice throws
    plot_dice_counts(
        count_100000,
        title="Dice Roll Distribution (100,000 Rolls)",
        xlabel="Dice Value",
        ylabel="Count"
    )

dice_simulation()
