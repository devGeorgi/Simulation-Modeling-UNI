import random
import matplotlib.pyplot as plt

def simulate_transmission(amount):
    """
    Simulates the transmission of information in a sensor network.

    Parameters:
    - amount (int): Total number of cells in the network.

    Returns:
    - history (dict): Dictionary of timestep to normalized informed count (alpha).
    """
    history = {}
    timestep = 0
    informed_cells = 1

    # Initialize the grid and randomly inform one cell
    grid = [0 for _ in range(amount)]
    cell = random.randint(0, amount - 1)
    grid[cell] = 1

    # Record the initial state
    history[timestep] = informed_cells / amount

    # Simulate the spread of information
    while informed_cells < amount:
        timestep += 1
        neighbor = random.randint(0, amount - 1)

        if grid[neighbor] == 0:  # Inform the new cell
            informed_cells += 1
            grid[neighbor] = 1

        # Update history
        history[timestep] = informed_cells / amount

    return history

# Different cell amounts to simulate
amounts = [5, 10, 30, 50, 100]
colors = ['b', 'g', 'r', 'c', 'purple']

plt.figure(figsize=(12, 8))

for i, amount in enumerate(amounts):
    # Run the simulation
    history = simulate_transmission(amount)
    timesteps = list(history.keys())
    normalized_informed = list(history.values())
    
    # Plot the results
    plt.plot(timesteps, normalized_informed, marker=',', linestyle='-', linewidth=1, 
             label=f'N = {amount}', color=colors[i])

# Finalize the plot
plt.title("Normalized Informed Cells Over Time in Sensor Networks", fontsize=16)
plt.xlabel("Timesteps", fontsize=14)
plt.ylabel("Normalized Informed Cells (α = I/N)", fontsize=14)
plt.grid(True)
plt.legend(fontsize=12)
plt.tight_layout()
plt.show()
