import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

def fracture_simulation(rows=10, cols=10, breaking_point=4, delay=0, forceadd=0.01):
    total_cells = rows * cols
    timestep = 1
    broken_frequency = {}  # Dictionary to track frequency of broken cell counts

    # Initialize the network with random values between 0 and 3.99
    network = np.round(np.random.uniform(0, 3.99, (rows, cols)), 2)

    # Dynamically adjust the color map based on breaking_point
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
    fig = plt.figure(figsize=(12, 10))
    grid = plt.GridSpec(3, 2, height_ratios=[1, 1, 0.5])  # Adjust layout

    ax1 = fig.add_subplot(grid[0, 0])
    ax2 = fig.add_subplot(grid[0, 1])
    ax3 = fig.add_subplot(grid[2, :])  # Full width for the frequency graph

    im = ax2.imshow(network, cmap=custom_cmap, vmin=0, vmax=breaking_point)
    cbar = fig.colorbar(im, ax=ax2, orientation='vertical', fraction=0.046, pad=0.04)
    ax2.set_title('Energy Levels Visualization')

    try:
        while timestep <= 1000:  # Stop after 1000 timesteps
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
            broken_this_step = 0
            for i in range(rows):
                for j in range(cols):
                    # Add forceadd to all cells
                    network[i][j] += forceadd

                    # Break cells that reach or exceed the breaking point
                    if network[i][j] >= breaking_point:
                        broken_this_step += 1

                        # Distribute energy to neighbors
                        if i > 0:
                            network[i-1][j] += network[i][j] / 4
                        if i < rows - 1:
                            network[i+1][j] += network[i][j] / 4
                        if j > 0:
                            network[i][j-1] += network[i][j] / 4
                        if j < cols - 1:
                            network[i][j+1] += network[i][j] / 4

                        # Reset the broken cell's energy to 0
                        network[i][j] = 0

            # Update the broken frequency dictionary
            if broken_this_step > 0:
                if broken_this_step not in broken_frequency:
                    broken_frequency[broken_this_step] = 0
                broken_frequency[broken_this_step] += 1

            # Update the frequency plot (bottom)
            ax3.clear()
            ax3.bar(broken_frequency.keys(), broken_frequency.values(), color='blue', edgecolor='black')
            ax3.set_title('Frequency of Broken Cells')
            ax3.set_xlabel('Number of Cells Broken')
            ax3.set_ylabel('Frequency')
            ax3.set_xlim(0, total_cells)  # Set x-axis from 0 to total_cells

            # Adjust y-axis dynamically with a minimum range
            current_max_frequency = max(broken_frequency.values()) if broken_frequency else 0
            ax3.set_ylim(0, max(10, current_max_frequency + 2))

            # Update the color grid (middle)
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
        print("Broken frequency:", broken_frequency)

    plt.ioff()
    plt.show()

fracture_simulation()
