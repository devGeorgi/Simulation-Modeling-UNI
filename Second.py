import random
import matplotlib.pyplot as plt
import numpy as np

def infection_simulation():
    # Initialize variables
    history = {}
    rows, cols = 32, 32
    total_cells = rows * cols
    infected = 1
    infection_prob = 0.25

    timestep = 1
    network = np.zeros((rows, cols), dtype=int)

    # Select a random initial infected cell
    initial_infected = (random.randint(0, rows - 1), random.randint(0, cols - 1))
    network[initial_infected] = 1
    history[timestep] = infected

    # Set up the figure for plotting
    fig, (ax_grid, ax_graph) = plt.subplots(2, 1, figsize=(12, 8))
    fig.suptitle('Infection Spread Simulation', fontsize=16)

    # Visualize the grid
    im = ax_grid.imshow(network, cmap='binary', interpolation='nearest')
    ax_grid.set_title("Infection Grid")

    # Set up the graph for tracking infected over time
    line, = ax_graph.plot([], [], 'r-')
    ax_graph.set_xlim(0, 100)  # Initial limit, will update dynamically
    ax_graph.set_ylim(0, total_cells)
    ax_graph.set_xlabel('Time (Timesteps)')
    ax_graph.set_ylabel('Infected Count')
    ax_graph.set_title(f'Infected Count over Time (Infection Probability: {infection_prob * 100}%)')

    plt.tight_layout()

    # Start the simulation
    while infected < total_cells:
        # Stop if the plot window is closed
        if not plt.fignum_exists(fig.number):
            print("Plot window closed. Simulation stopped.")
            break

        # Infect new cells based on the infection probability
        for _ in range(infected):
            r, c = random.randint(0, rows - 1), random.randint(0, cols - 1)
            if random.random() < infection_prob and network[r, c] == 0:
                network[r, c] = 1
                infected += 1

        # Update timestep and history
        timestep += 1
        history[timestep] = infected

        # Update the plot visuals
        im.set_array(network)
        line.set_data(list(history.keys()), list(history.values()))
        ax_graph.set_xlim(0, timestep)
        fig.suptitle(f'Infection Spread Simulation - Timestep: {timestep}', fontsize=16)

        plt.pause(0.1)

    plt.show()

infection_simulation()
