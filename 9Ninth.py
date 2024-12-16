import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from scipy.ndimage import label  # For ensuring connected regions

def fracture_simulation(rows=10, cols=10, delay=0, forceadd=0.001):
    total_cells = rows * cols
    active_cells_count = total_cells // 5  # Number of active cells
    timestep = 1

    # Initialize the network with zeros
    network = np.zeros((rows, cols))
    breaking_points = np.full((rows, cols), np.inf)  # Set all breaking points to infinity initially

    # Generate a contiguous cluster of active cells
    cluster = np.zeros((rows, cols), dtype=bool)
    cluster_size = 0
    while cluster_size < active_cells_count:
        cluster.fill(False)
        # Generate random starting point
        start_row = np.random.randint(rows)
        start_col = np.random.randint(cols)
        cluster[start_row, start_col] = True
        labeled_array, _ = label(cluster)  # Label connected regions
        cluster = labeled_array == 1  # Keep only the first region
        cluster_size = cluster.sum()

    # If the cluster is too large, randomly remove excess cells
    if cluster_size > active_cells_count:
        active_indices = np.argwhere(cluster)
        excess = cluster_size - active_cells_count
        remove_indices = np.random.choice(len(active_indices), excess, replace=False)
        for idx in remove_indices:
            cluster[tuple(active_indices[idx])] = False

    # Get the final list of active indices
    active_indices = np.argwhere(cluster)

    # Assign breaking points and initial energy to the active cells
    for i, j in active_indices:
        breaking_points[i, j] = np.random.uniform(0, 4)  # Breaking point between 0 and 4
        network[i, j] = np.random.uniform(0, breaking_points[i, j])  # Initial energy between 0 and breaking_point

    # Dynamically adjust the color map
    colors = [
        (0, 0, 1),  # Blue for low values
        (1, 0, 0),  # Red at breaking_point
        (0.5, 0, 0),  # Dark red above breaking_point
        (0, 0, 0)   # Black for cells that break
    ]
    nodes = [0.0, 0.8, 0.9, 1.0]
    custom_cmap = LinearSegmentedColormap.from_list("enhanced_cmap", list(zip(nodes, colors)))

    # Initialize the plot
    plt.ion()
    fig = plt.figure(figsize=(12, 6))
    grid = plt.GridSpec(1, 2)  # Only numerical grid and color visualization

    ax1 = fig.add_subplot(grid[0, 0])
    ax2 = fig.add_subplot(grid[0, 1])

    im = ax2.imshow(network, cmap=custom_cmap, vmin=0, vmax=4)
    cbar = fig.colorbar(im, ax=ax2, orientation='vertical', fraction=0.046, pad=0.04)
    ax2.set_title('Energy Levels Visualization')

    try:
        while True:
            if not plt.fignum_exists(fig.number):
                break

            # Numerical grid (left)
            ax1.clear()
            ax1.set_title(f'Fracture Simulation - Timestep {timestep}')
            ax1.set_xlim(-0.5, cols - 0.5)
            ax1.set_ylim(rows - 0.5, -0.5)
            ax1.set_xticks(range(cols))
            ax1.set_yticks(range(rows))
            ax1.grid(True)

            for i in range(rows):
                for j in range(cols):
                    ax1.text(j, i, f'{network[i, j]:.2f}', ha='center', va='center',
                             fontsize=8, color='black')

            # Count and update broken cells
            for i, j in active_indices:
                if network[i, j] < breaking_points[i, j]:
                    # Add forceadd to the cell
                    network[i, j] += forceadd

                    if network[i, j] >= breaking_points[i, j]:
                        # Distribute the forceadd to neighbors
                        distributed_value = forceadd / 4
                        if i > 0:
                            network[i-1, j] += distributed_value
                        if i < rows - 1:
                            network[i+1, j] += distributed_value
                        if j > 0:
                            network[i, j-1] += distributed_value
                        if j < cols - 1:
                            network[i, j+1] += distributed_value

            # Check termination condition: stop when all active cells reach their breaking point
            if all(network[i, j] >= breaking_points[i, j] for i, j in active_indices):
                print("All active cells have reached their breaking point.")
                break

            # Update the color grid (right)
            im.set_data(network)
            cbar.update_normal(im)

            if delay > 0:
                plt.pause(delay)
            else:
                fig.canvas.draw()
                fig.canvas.flush_events()

            timestep += 1

    except KeyboardInterrupt:
        print("Simulation terminated by user.")

    plt.ioff()
    plt.show()

fracture_simulation()
