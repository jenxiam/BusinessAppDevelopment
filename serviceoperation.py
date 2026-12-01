'''
Service operation will be responsible for managing service logs, such as editing and removing or generating a text report of total revenue, total operations, and revenue per service.
It will also provide functions to view the service log and generate graphs based on the service data.
'''

import csv
import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")

# This function opens ServiceLog.csv and prints out the contents of the file to the terminal.
def view_service_log():
    with open("ServiceLog.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

# This function generates a report of total revenue, total operations, and revenue per service based on the data in ServiceLog.csv.
def generate_report():
    with open("ServiceLog.csv", "r") as f:
        reader = csv.reader(f)
        rows = list(reader)
    total_revenue = sum(float(row[3]) for row in rows[1:])
    total_operations = len(rows) - 1
    revenue_per_service = {}
    for row in rows[1:]:
        service = row[2]
        cost = float(row[3])
        if service in revenue_per_service:
            revenue_per_service[service] += cost
        else:
            revenue_per_service[service] = cost

    print(f"\nReport:")
    print(f"{"=" * 29}")
    print(f"\nTotal Revenue: ${total_revenue:.2f}")
    print(f"Total Operations: {total_operations}")
    print(f"\nRevenue per Service:\n")
    for service, revenue in revenue_per_service.items():
        print(f"{service}: ${revenue:.2f}")
    print(f"\n{"=" * 29}\n")

# This function allows the user to add or remove service logs from ServiceLog.csv.
def add_or_remove_log():
    print(f"\nLog editing options:")
    print(f"{"=" * 29}")
    choice = input(f"1. Add Service Log\n2. Remove Service Log\n3. Return to Main Menu\n{f'{"=" * 29}\n'}\nEnter your choice: ")
    
    if choice == "1": # This option allows the user to add a new service log entry to ServiceLog.csv.
        with open("ServiceLog.csv", "a", newline="") as f:
            writer = csv.writer(f)
            name = input("Enter name: ")
            employee = input("Enter employee: ")
            service = input("Enter service: ")
            cost = float(input("Enter cost: "))
            writer.writerow([name, employee, service, f"{cost:.2f}"])
    elif choice == "2": # This option allows the user to remove a service log entry from ServiceLog.csv based on the name of the customer.
        with open("ServiceLog.csv", "r") as f:
            reader = csv.reader(f)
            rows = list(reader)
        name_to_remove = input("Enter name to remove: ")
        if rows:
            header, data_rows = rows[0], rows[1:]
            filtered = [row for row in data_rows if not row or row[0] != name_to_remove] # Filters out the rows that match the name to remove and removes the most recent entry if there are multiple entries with the same name.
            row_write = [header] + filtered
        else:
            row_write = []
        with open("ServiceLog.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(row_write)
    elif choice == "3": # Handles the return to the main menu option.
        return
    else:
        print("Invalid choice. Please try again.")

def generate_graph(): # This function generates a bar graph of the number of times each service has been performed based on the data in ServiceLog.csv.
    with open("ServiceLog.csv", "r") as f:
        reader = csv.reader(f)
        rows = list(reader)
    services = [row[2] for row in rows[1:]]
    count = {}
    for service in services:
        if service in count:
            count[service] += 1
        else:
            count[service] = 1
    sorted_counts = sorted(count.items(), key=lambda item: item[1], reverse=True)
    labels = [item[0] for item in sorted_counts]
    values = [item[1] for item in sorted_counts]

    colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2"]
    figure, axis = plt.subplots(figsize=(9, 5), dpi=150)
    bars = axis.bar(labels, values, color=colors[:len(labels)], edgecolor="white")
    axis.bar_label(bars, padding=4)
    axis.set_xlabel("Service", fontsize=11)
    axis.set_ylabel("Number of Services", fontsize=11)
    axis.set_title("Current Service Demand", fontsize=14, weight="bold", pad=12)
    axis.grid(axis="y", linestyle="--", alpha=0.35)
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    figure.tight_layout()
    figure.savefig("ServiceLogGraph.png", dpi=300, bbox_inches="tight")
    plt.show()
    plt.close(figure)
