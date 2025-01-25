import matplotlib.pyplot as plt
import numpy as np

def landslide_simulation(rows=32, cols=32, cluster_size=100, increment=0.01, max_value=4):
    """
    Simulates landslides and avalanches within a selected cluster.

    Parameters:
    - rows, cols: Dimensions of the grid.
    - cluster_size: Number of cells in the cluster.
    - increment: Force added to each cell per timestep.
    - max_value: The maximum value a cell can reach before redistributing.
    """
    # Initialize the grid with random values between 0 and max_value
    grid = np.random.uniform(0, max_value, (rows, cols))

    # Randomly select a connected cluster of cells that touches the edges
    start_row = np.random.choice([0, rows - int(np.sqrt(cluster_size))])
    start_col = np.random.choice([0, cols - int(np.sqrt(cluster_size))])

    cluster = [(r, c) for r in range(start_row, start_row + int(np.sqrt(cluster_size)))
               for c in range(start_col, start_col + int(np.sqrt(cluster_size)))]

    # Visualization setup
    plt.ion()
    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(grid, cmap='coolwarm', vmin=0, vmax=max_value)
    plt.colorbar(im, ax=ax)

    timestep = 0

    try:
        while True:
            timestep += 1

            # Add increment to each cell in the cluster
            for r, c in cluster:
                grid[r, c] += increment

                # Redistribute if the value exceeds max_value
                if grid[r, c] >= max_value:
                    overflow = grid[r, c] - max_value
                    grid[r, c] = max_value

                    # Distribute overflow to neighbors in the cluster
                    neighbors = [(r+dr, c+dc) for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]
                                 if (r+dr, c+dc) in cluster]
                    for nr, nc in neighbors:
                        grid[nr, nc] += overflow / len(neighbors)

            # Update visualization
            im.set_data(grid)
            ax.set_title(f"Landslide Simulation - Timestep {timestep}")
            plt.pause(0.1)

            # Check stopping condition (all cells in the cluster reach max_value)
            if all(grid[r, c] >= max_value for r, c in cluster):
                print(f"Simulation completed in {timestep} timesteps.")
                break

    except KeyboardInterrupt:
        print("Simulation interrupted by user.")

    plt.ioff()
    plt.show()

# Run the simulation
landslide_simulation()