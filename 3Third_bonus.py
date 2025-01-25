import random
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches  # For creating a custom legend
from matplotlib.colors import ListedColormap, BoundaryNorm

def virus_simulation(infection_prob=1, infection_duration=5, immunity_duration=5, max_timesteps=1000):
    """
    Simulates virus spread in a grid network of computers.
    """
    # Network dimensions and initialization
    rows, cols = 100, 100
    total_computers = rows * cols

    # States: 0 = healthy (blue), 1 = infected (red), 2 = immune (green)
    network = np.zeros((rows, cols), dtype=int)
    infection_times = np.full((rows, cols), -1)  # Track infection/immunity times
    infected_history = []

    # Initial infection
    initial_infected = (random.randint(0, rows - 1), random.randint(0, cols - 1))
    network[initial_infected] = 1
    infection_times[initial_infected] = 0
    infected_history.append(1)

    timestep = 0

    # Set up figure and legend for plotting
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10))
    cmap = ListedColormap(['blue', 'red', 'green'])
    bounds = [0, 1, 2, 3]
    norm = BoundaryNorm(bounds, cmap.N)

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

        ax2.clear()
        ax2.plot(infected_history, 'r-', label='Infected Computers')
        ax2.set_title(f"Infected Count over Time (Infection Probability: {infection_prob * 100}%)", fontsize=14)
        ax2.set_xlabel("Time (Timesteps)", fontsize=12)
        ax2.set_ylabel("Number of Infected", fontsize=12)
        ax2.set_xlim(0, max(timestep, 10))  # Dynamically adjust x-axis
        ax2.set_ylim(0, total_computers)

    # Simulation loop
    try:
        while timestep < max_timesteps:
            timestep += 1

            infected_indices = np.argwhere(network == 1)  # Get all infected computers
            for r, c in infected_indices:
                # Spread the virus
                if random.random() < infection_prob:
                    target_row, target_col = random.randint(0, rows - 1), random.randint(0, cols - 1)
                    if network[target_row, target_col] == 0:  # Target is healthy
                        network[target_row, target_col] = 1
                        infection_times[target_row, target_col] = timestep

                # Check if the infected computer should become immune
                if timestep - infection_times[r, c] >= infection_duration:
                    network[r, c] = 2  # Become immune
                    infection_times[r, c] = timestep  # Reset timer for immunity

            immune_indices = np.argwhere(network == 2)  # Get all immune computers
            for r, c in immune_indices:
                # Check if the immune computer should become healthy
                if timestep - infection_times[r, c] >= immunity_duration:
                    network[r, c] = 0  # Become healthy

            infected_count = np.sum(network == 1)
            infected_history.append(infected_count)

            # Update the plots
            update_plots()
            plt.pause(0.1)

            if not plt.fignum_exists(fig.number):  # Break if the plot window is closed
                break

        plt.show()

    except KeyboardInterrupt:
        print("Simulation stopped manually.")

# Run the simulation
virus_simulation()
