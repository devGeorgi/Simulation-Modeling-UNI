import random
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches  # For creating a custom legend
from matplotlib.colors import ListedColormap, BoundaryNorm  # Correct import

def virus_simulation(beta, recovery_steps, immune_random):
    # Dimensions of the network
    rows, cols = 32, 32
    total_computers = rows * cols

    # States: 0 = healthy (blue), 1 = infected (red), 2 = immune (green)
    network = np.zeros((rows, cols), dtype=int)

    # History of infected computers over time
    infected_history = []

    # Initial infection in a random position
    initial_infected = (random.randint(0, rows-1), random.randint(0, cols-1))
    network[initial_infected] = 1
    infected_history.append(1)

    # Infection time for each computer for recovery tracking
    infection_times = np.full((rows, cols), -1)
    infection_times[initial_infected] = 0  # Initial infected at time 0

    timestep = 0
    infected_count = 1

    # Set up figure for plotting
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10))

    # Custom colormap for states
    cmap = ListedColormap(['blue', 'red', 'green'])  # Corrected import here
    bounds = [0, 1, 2, 3]
    norm = BoundaryNorm(bounds, cmap.N)

    # Legends for the grid
    blue_patch = mpatches.Patch(color='blue', label='Healthy')
    red_patch = mpatches.Patch(color='red', label='Infected')
    green_patch = mpatches.Patch(color='green', label='Immune')

    while infected_count > 0 and infected_count < total_computers:
        timestep += 1
        new_infections = 0

        for r in range(rows):
            for c in range(cols):
                if network[r, c] == 1:  # If the computer is infected
                    # Spread the virus to any random computer in the grid
                    if random.random() < beta:
                        rand_r, rand_c = random.randint(0, rows - 1), random.randint(0, cols - 1)
                        if network[rand_r, rand_c] == 0:  # If the random computer is healthy
                            network[rand_r, rand_c] = 1
                            infection_times[rand_r, rand_c] = timestep
                            new_infections += 1

                    # Check if it's time for recovery
                    recovery_time = random.randint(1, 100) if immune_random else recovery_steps
                    if timestep - infection_times[r, c] >= recovery_time:
                        network[r, c] = 2  # Become immune

        infected_count = np.sum(network == 1)
        infected_history.append(infected_count)

        # Update the plot for the grid and infected count
        ax1.clear()
        ax1.imshow(network, cmap=cmap, norm=norm, interpolation='nearest')
        # Update the grid title to include the Timestep
        ax1.set_title(f"Infection Spread Simulation - Timestep: {timestep}", fontsize=14)

        # Add custom legend to the grid
        ax1.legend(handles=[blue_patch, red_patch, green_patch], loc='upper right')

        ax2.clear()
        ax2.plot(infected_history, 'r-', label='Infected Computers')
        ax2.set_title(f"Infected Count over Time (Infection Probability: {beta * 100}%)", fontsize=14)
        ax2.set_xlabel("Time (Timesteps)", fontsize=12)
        ax2.set_ylabel("Number of Infected", fontsize=12)
        ax2.set_xlim(0, timestep)
        ax2.set_ylim(0, total_computers)

        plt.pause(0.1)

    plt.show()

# Run the simulation
virus_simulation(beta=1, recovery_steps=10, immune_random=True)
