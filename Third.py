import random
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches  # For creating a custom legend
from matplotlib.colors import ListedColormap, BoundaryNorm

def virus_simulation(infection_prob=1, recovery_steps=10, immune_random=True):
    """
    Simulates virus spread in a grid network of computers.
    
    Parameters:
    infection_prob (float): Probability of each infected computer infecting another per timestep.
    recovery_steps (int): Fixed timesteps for an infected computer to recover if immune_random is False.
    immune_random (bool): If True, recovery time is random between 1 and 100 timesteps.
    """
    # Network dimensions and initialization
    rows, cols = 32, 32
    total_computers = rows * cols

    # States: 0 = healthy (blue), 1 = infected (red), 2 = immune (green)
    network = np.zeros((rows, cols), dtype=int)
    infected_history = []

    # Initial infection
    initial_infected = (random.randint(0, rows-1), random.randint(0, cols-1))
    network[initial_infected] = 1
    infected_history.append(1)

    # Infection times for tracking immunity
    infection_times = np.full((rows, cols), -1)
    infection_times[initial_infected] = 0

    timestep = 0

    # Set up figure and legend for plotting
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10))
    cmap = ListedColormap(['blue', 'red', 'green'])
    bounds = [0, 1, 2, 3]
    norm = BoundaryNorm(bounds, cmap.N)

    # Move legend setup outside loop to avoid redundancy
    legend_patches = [
        mpatches.Patch(color='blue', label='Healthy'),
        mpatches.Patch(color='red', label='Infected'),
        mpatches.Patch(color='green', label='Immune')
    ]
    ax1.legend(handles=legend_patches, loc='upper right')

    def update_plots():
        """Updates the grid and infected count plots."""
        ax1.clear()
        ax1.imshow(network, cmap=cmap, norm=norm, interpolation='nearest')
        ax1.set_title(f"Infection Spread Simulation - Timestep: {timestep}", fontsize=14)
        ax1.legend(handles=legend_patches, loc='upper right')

        ax2.clear()
        ax2.plot(infected_history, 'r-', label='Infected Computers')
        ax2.set_title(f"Infected Count over Time (Infection Probability: {infection_prob * 100}%)", fontsize=14)
        ax2.set_xlabel("Time (Timesteps)", fontsize=12)
        ax2.set_ylabel("Number of Infected", fontsize=12)
        ax2.set_xlim(0, timestep)
        ax2.set_ylim(0, total_computers)

    # Simulation loop (end when there are no infected computers left)
    while np.any(network == 1):
        timestep += 1

        for r in range(rows):
            for c in range(cols):
                if network[r, c] == 1:  # If infected
                    # Spread the virus to any random computer in the grid
                    if random.random() < infection_prob:
                        target_row, target_col = random.randint(0, rows - 1), random.randint(0, cols - 1)
                        if network[target_row, target_col] == 0:
                            network[target_row, target_col] = 1
                            infection_times[target_row, target_col] = timestep

                    # Check if it's time for recovery based on infection time
                    recovery_time = random.randint(20, 50) if immune_random else recovery_steps
                    if timestep - infection_times[r, c] >= recovery_time:
                        network[r, c] = 2  # Become immune

        infected_count = np.sum(network == 1)
        infected_history.append(infected_count)

        # Update the plots
        update_plots()
        plt.pause(0.1)

    plt.show()

# Run the simulation
virus_simulation()
