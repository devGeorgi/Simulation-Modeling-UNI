import random
import matplotlib.pyplot as plt
import numpy as np

def information_spread_simulation(transmission_probs, grid_size=20):
    rows, cols = grid_size, grid_size
    total_cells = rows * cols
    
    plt.figure(figsize=(10, 6))

    # Simulate for each transmission probability
    for transmission_prob in transmission_probs:
        informed_count_history = []

        # Initialize the grid and starting condition
        network = np.zeros((rows, cols), dtype=int)
        initial_informed = (random.randint(0, rows - 1), random.randint(0, cols - 1))
        network[initial_informed] = 1
        informed_count_history.append(1)

        timestep = 1

        # Spread information until all cells are informed
        while informed_count_history[-1] < total_cells:
            # Randomly select a cell
            new_informed = (random.randint(0, rows - 1), random.randint(0, cols - 1))
            if network[new_informed] == 0:  # If the cell is not yet informed
                # Determine if it becomes informed based on probability
                if random.random() < transmission_prob:
                    network[new_informed] = 1
                    informed_count_history.append(informed_count_history[-1] + 1)
                else:
                    informed_count_history.append(informed_count_history[-1])
            else:
                informed_count_history.append(informed_count_history[-1])
            
            timestep += 1

        # Plot the results for this transmission probability
        plt.plot(
            range(len(informed_count_history)), 
            informed_count_history, 
            label=f"p = {transmission_prob}"
        )

    # Finalize the plot
    plt.title("Information Spread Over Time", fontsize=16)
    plt.xlabel("Timestep", fontsize=14)
    plt.ylabel("Number of Informed Cells", fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(fontsize=12)
    plt.tight_layout()
    plt.show()

# Run the simulation for multiple probabilities
transmission_probs = [0.3, 0.5, 0.8, 1.0]
information_spread_simulation(transmission_probs)
