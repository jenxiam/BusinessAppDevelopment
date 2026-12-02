'''
This file will be responsible for simulations, allowing for configuration of simulations OR to test a new product given its name, how many days tested, and price point.
This file will also be responsible for graphing and graph configuration.
'''

import random
import csv
import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid") # AI graphing code to set the style of the graphs to a clean and modern look.

services = {
    "Virus removal": 50.00,
    "Repair": 100.00,
    "Cleaning": 25.00,
    "Troubleshooting": 30.00
}

def future_simulation(): # Runs a 1000-trial simulation with current services and displays a graph of the results to predict future profits based on current services demand.
    trials = 1000
    print(f"\nRunning a {trials}-trial simulation with current services...")
    print(f"{'=' * 29}\n")
    for item, price in services.items():
        total_profit = 0
        for i in range(trials):
            daily_sales = random.randint(0, 100)
            daily_profit = daily_sales * price
            total_profit += daily_profit
        average_profit = total_profit / trials
        print(f"Average profit for {item}: ${average_profit:.2f}")
    print(f"\n{"=" * 29}\n")

def configure_simulation(): # Allows the user to configure a simulation by entering the product name, number of days tested, and price point.
    product_name = input("Enter the product name: ")
    try:
        days_tested = int(input("Enter the number of days tested: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return configure_simulation()
    try:
        price_point = float(input("Enter the price point: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return configure_simulation()
    return product_name, days_tested, price_point

def run_simulation(): # Runs a simulation with user-defined parameters and displays a graph of the results.
    product_name, days_tested, price_point = configure_simulation() # Gets the product name, number of days tested, and price point from the user.
    daily_profits = []
    for day in range(days_tested):
        daily_sales = random.randint(0, 100)
        daily_profit = daily_sales * price_point
        daily_profits.append(daily_profit)
    with open("SimulationHistory.csv", "a+", newline="") as f:
        f.seek(0) # Move the file pointer to the beginning of the file to read existing rows and determine the next simulation number.
        rows = list(csv.DictReader(f))
        simulation_number = 0
        for row in rows:
            row_number = int(row["SimulationNumber"])
            if row_number > simulation_number:
                simulation_number = row_number
        simulation_number += 1
        f.seek(0, 2) # Move the file pointer to the end of the file to append new rows.
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["SimulationNumber", "ProductName", "DayCount", "Profit"])
        for day_count, daily_profit in enumerate(daily_profits, start=1):
            writer.writerow([simulation_number, product_name, day_count, daily_profit])

    # AI polished graphing code.
    day_counts = list(range(1, days_tested + 1))
    figure, axis = plt.subplots(figsize=(9, 5), dpi=150)
    axis.plot(day_counts, daily_profits, color="#4C72B0", linewidth=2.5,
              marker="o", markersize=4)
    axis.fill_between(day_counts, daily_profits, alpha=0.15, color="#4C72B0")
    axis.set_xlabel("Day", fontsize=11)
    axis.set_ylabel("Daily Profit", fontsize=11)
    axis.set_title(
        f"Simulation {simulation_number} Profit by Day: {product_name}",
        fontsize=14,
        weight="bold",
        pad=12
    )
    
    axis.grid(axis="y", linestyle="--", alpha=0.35)
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    figure.tight_layout()
    figure.savefig(
        f"Simulation_{simulation_number}_ProfitGraph.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close(figure)
    return simulation_number

def fetch_simulation(simulation_number): # Fetches a specific simulation from SimulationHistory.csv and displays a graph of the results.
    with open("SimulationHistory.csv", "r") as f:
        rows = []
        for row in csv.DictReader(f):
            if row["SimulationNumber"] == str(simulation_number):
                rows.append(row)
    if not rows:
        return None

    day_counts = []
    daily_profits = []
    for row in rows:
        day_counts.append(int(row["DayCount"]))
        daily_profits.append(float(row["Profit"]))

    # AI polished graphing code.
    
    figure, axis = plt.subplots(figsize=(9, 5), dpi=150)
    axis.plot(day_counts, daily_profits, color="#4C72B0", linewidth=2.5,
              marker="o", markersize=4)
    axis.fill_between(day_counts, daily_profits, alpha=0.15, color="#4C72B0")
    axis.set_xlabel("Day", fontsize=11)
    axis.set_ylabel("Daily Profit", fontsize=11)
    axis.set_title(
        f"Simulation {simulation_number} Profit by Day: {rows[0]['ProductName']}",
        fontsize=14,
        weight="bold",
        pad=12
    )
    axis.grid(axis="y", linestyle="--", alpha=0.35)
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    figure.tight_layout()
    figure.savefig(
        f"Simulation_{simulation_number}_ProfitGraph.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close(figure)

def fetch_simulation_numbers(): # Fetches and displays all available simulation numbers from SimulationHistory.csv.
    with open("SimulationHistory.csv", "r") as f:
        rows = list(csv.DictReader(f))
    simulation_numbers = []
    for row in rows:
        number = int(row["SimulationNumber"])
        if number not in simulation_numbers:
            simulation_numbers.append(number)
    for index in range(len(simulation_numbers)):
        for next_index in range(index + 1, len(simulation_numbers)):
            if simulation_numbers[next_index] < simulation_numbers[index]:
                temporary_number = simulation_numbers[index]
                simulation_numbers[index] = simulation_numbers[next_index]
                simulation_numbers[next_index] = temporary_number
    print(f"\nAvailable Simulation Numbers:")
    print(f"{"=" * 29}")
    for number in simulation_numbers:
        print(f"\n{number}")
    print(f"\n{"=" * 29}\n")
