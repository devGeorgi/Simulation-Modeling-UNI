import random
import matplotlib.pyplot as plt
import numpy as np

def infection_simulation(infection_prob, nodes=1000):
    # Initialize variables
    total_cells = nodes
    infected = 1
    timestep = 1
    network = np.zeros(nodes, dtype=int)

    # Select a random initial infected cell
    initial_infected = random.randint(0, nodes - 1)
    network[initial_infected] = 1

    # History of infected count over time for this probability
    history = {timestep: infected}

    # Start the simulation
    while infected < total_cells:
        # Infect new cells based on the infection probability
        for _ in range(infected):
            target = random.randint(0, nodes - 1)
            if random.random() < infection_prob and network[target] == 0:
                network[target] = 1
                infected += 1

        # Update timestep and history
        timestep += 1
        history[timestep] = infected

    return history

def plot_infection_spread():
    probabilities = [1, 0.8, 0.5, 0.2]
    plt.figure(figsize=(12, 8))
    plt.title('Infection Spread Simulation - Infected Count over Time')
    plt.xlabel('Time (Timesteps)')
    plt.ylabel('Infected Count')

    # Run simulation for each probability and plot results
    for prob in probabilities:
        history = infection_simulation(prob)
        plt.plot(list(history.keys()), list(history.values()), label=f'Infection Probability: {prob}')

    plt.legend()
    plt.show()

plot_infection_spread()