import random
import matplotlib.pyplot as plt
import numpy as np

def main():
    history = {}
    rows, cols = 32, 32
    total = rows * cols
    infected = 1
    probability_of_infection = 0.25

    timestep = 1

    network = np.zeros((rows, cols), dtype=int)
    initial_infected = (random.randint(0, rows-1), random.randint(0, cols-1))
    network[initial_infected] = 1

    history.update({timestep: infected})

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    im = ax1.imshow(network, cmap='binary', interpolation='nearest')
    line, = ax2.plot([], [], 'r-')
    ax2.set_xlim(0, 100)  # Adjust as needed
    ax2.set_ylim(0, total)
    ax2.set_xlabel('Time')
    ax2.set_ylabel('Infected')
    ax2.set_title(f'Infected vs Time with probability: {probability_of_infection * 100}%')

    plt.tight_layout()

    while infected < total:
        for _ in range(infected):
            r, c = random.randint(0, rows-1), random.randint(0, cols-1)

            if random.random() < probability_of_infection and network[r, c] == 0:
                network[r, c] = 1
                infected += 1
        
        timestep += 1
        history.update({timestep: infected})

        # Update the plot
        im.set_array(network)
        line.set_data(list(history.keys()), list(history.values()))
        ax2.set_xlim(0, timestep)
        plt.suptitle(f'Infection Simulation - Timestep: {timestep}')
        
        plt.pause(0.1)  # Pause to allow for animation

    plt.show()

main()