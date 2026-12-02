# Business App Development Final Project

```text
Author: Jenxiam
Date: 11/9/2026
Class: BMIS365
```
## Business Problem
The main purpose of this project is to be an app that a business can use to keep track of service operations such as:

- Recording work performed for customers.
- Graphing data in the form of product launches and potential income.
- Graphing already-existing products to compare performance.

## Business Question

Which service (virus removal, repair, cleaning, or troubleshooting) generates the most revenue?

## Functions & Functions

- ``view_service_log()``
```
This function reads ServiceLog.csv and prints all lines.
```
- ``add_or_remove_log()``
```
This function adds or remove logs at the user's request.
```
- ``run_simulation()``
```
This function runs a custom simulation where the user can pick the product name, how many days it will run for, and the product price point. It will then store that data found in SimulationHistory.csv.
```
- ``generate_graph()``
```
This function generates a graph based off the current product data found in ServiceLog.csv.
```
- ``fetch_simulation()``
```
This function takes an input from the user (a simulation number), reads SimulationHistory.csv for the simulation number, and graphs the data.
```
- ``configure_simulation()``
```
This function takes input from the user (product name, days tested, and cost) for run_simulation.
```
- ``generate_report()``
```
Generates a report of current sales of current products and their profits.
```
- ``fetch_simulation_numbers()``
```
Searches SimulationHistory.csv for simulation numbers and returns them to use in fetch_simulation().
```
- ``future_simulation()``
```
Generates and prints results of a 1000-trial test of all current products' price points to predict how much possible revenue there will be.
```

## How to Run
1. Open the project folder in VS Code.
2. Install `matplotlib` with `python -m pip install matplotlib` .
3. Run `main.py` with `python .\main.py` .
4. Choose an option from the menu.

## Main Menu Options
1. View Service Log
2. Generate Report (Text)
3. Add or Remove Service Log
4. Run Simulation
5. View Current Product Performance (Graph)
6. Exit
7. Clear Output

## Add or Remove Service Log Menu
1. Add Service Log
2. Remove Service Log
3. Return to Main Menu

## Simulation Menu Options
1. Run Simulation
2. Run Product Simulation
3. Fetch Simulation Numbers
4. View Previous Simulation
5. Return to Main Menu

## Files
- `main.py` - Runs the menu.
- `ServiceLog.csv` - Product log data.
- `serviceoperation.py` - Handles all operations related to data.
- `servicesimulation.py` - Handles simulation inputs and produces simulations.
- `SimulationHistory.csv` - Simulation history log data.
- `.gitignore` - Ignores `.vscode` and `__pycache__`.
- `ServiceLogGraph.png` - Results from the generate_graph function found in serviceoperation.py.
- `Simulation_#_ProfitGraph.png` - Results from run_simulation function found in servicesimulation.py.

## Charts
![Total per service](ServiceLogGraph.png)
```
This graph shows the total amount of services by service. Troubleshooting has the most requests while repair has the least amount of requests.
```

![Total potential profit for a new product](Simulation_2_ProfitGraph.png)
```
This graph tests the launch of a new unreleased product. This is not net profit.
```
