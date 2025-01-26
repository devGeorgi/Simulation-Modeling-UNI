import random
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches
from matplotlib.colors import ListedColormap, BoundaryNorm

def virus_simulation(infection_prob=1, recovery_steps=10, immune_random=False):
    rows, cols = 32, 32
    total_computers = rows * cols
    network = np.zeros((rows, cols), dtype=int)  # 0 = Healthy, 1 = Infected, 2 = Immune
    infected_history = []

    # Initialize infection
    initial_infected = (random.randint(0, rows-1), random.randint(0, cols-1))
    network[initial_infected] = 1
    infected_history.append(1)

    # Track infection times
    infection_times = np.full((rows, cols), -1)  # -1 means never infected
    infection_times[initial_infected] = 0

    timestep = 0

    # Set up plot
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10))
    cmap = ListedColormap(['blue', 'red', 'green'])
    bounds = [0, 1, 2, 3]
    norm = BoundaryNorm(bounds, cmap.N)

    legend_patches = [
        mpatches.Patch(color='blue', label='Healthy'),
        mpatches.Patch(color='red', label='Infected'),
        mpatches.Patch(color='green', label='Immune')
    ]

    def update_plots():
        ax1.clear()
        ax1.imshow(network, cmap=cmap, norm=norm, interpolation='nearest')
        ax1.set_title(f"Infection Spread Simulation - Timestep: {timestep}", fontsize=14)
        ax1.legend(handles=legend_patches, loc='upper right')

        ax2.clear()
        ax2.plot(infected_history, 'r-', label='Infected Computers')  # Μόνο η κόκκινη γραμμή
        ax2.set_title(f"Infected Count over Time (Infection Probability: {infection_prob * 100}%)", fontsize=14)
        ax2.set_xlabel("Time (Timesteps)", fontsize=12)
        ax2.set_ylabel("Number of Infected", fontsize=12)
        ax2.set_xlim(0, timestep + 10)
        ax2.set_ylim(0, total_computers)

    # Simulation loop
    while np.any(network == 1):  # Continue while there are infected cells
        timestep += 1

        for r in range(rows):
            for c in range(cols):
                if network[r, c] == 1:  # If infected
                    if random.random() < infection_prob:
                        target_row, target_col = random.randint(0, rows - 1), random.randint(0, cols - 1)
                        if network[target_row, target_col] == 0:  # Only infect healthy cells
                            network[target_row, target_col] = 1
                            infection_times[target_row, target_col] = timestep

                    # Check if it's time to recover
                    if timestep - infection_times[r, c] == recovery_steps:
                        network[r, c] = 2  # Become immune

        infected_count = np.sum(network == 1)
        infected_history.append(infected_count)

        update_plots()

        if not plt.fignum_exists(fig.number):
            print("Simulation interrupted.")
            break

        plt.pause(0.1)

    plt.show()

# Run the simulation
virus_simulation()
