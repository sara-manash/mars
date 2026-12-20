
import csv

# Seçilmiş strategiyalar
SELECTED_ACTIONS = ["A1", "A5", "A6"]


def load_resources():
    with open("resources.csv", "r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def load_strategies():
    with open("strategies.csv", "r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def calculate_strategy():
    resources = load_resources()
    strategies = load_strategies()

    selected = [
        action for action in strategies
        if action["action_id"] in SELECTED_ACTIONS
    ]

    if len(selected) != len(SELECTED_ACTIONS):
        raise ValueError("Strategiya kodlarında səhv var!")

    energy = next(
        r for r in resources if r["resource"] == "energy"
    )

    initial_energy = float(energy["available"])
    initial_consumption = float(energy["consumption"])

    added_energy = sum(
        float(a["energy_add_kwh"]) for a in selected
    )

    savings = sum(
        float(a["saving_kwh_per_hour"]) for a in selected
    )

    new_energy = initial_energy + added_energy
    new_consumption = initial_consumption - savings

    if new_consumption <= 0:
        raise ValueError("İstehlak sıfır və ya mənfidir!")

    energy_hours = new_energy / new_consumption

    # Digər resursların müddəti dəyişmir
    resource_hours = []

    for resource in resources:
        if resource["resource"] == "energy":
            hours = energy_hours
        else:
            available = float(resource["available"])
            consumption = float(resource["consumption"])
            hours = available / consumption if consumption else float("inf")

        resource_hours.append(hours)

    colony_hours = min(resource_hours)

    print("\n===== KOMETA.py | STRATEGY =====")
    print("Selected actions:", ", ".join(SELECTED_ACTIONS))

    print(f"Initial energy: {initial_energy:.2f} kWh")
    print(f"New energy: {new_energy:.2f} kWh")
    print(f"Initial consumption: {initial_consumption:.2f} kWh/hour")
    print(f"New consumption: {new_consumption:.2f} kWh/hour")
    print(f"Energy duration: {energy_hours:.2f} hours")
    print(f"Colony duration: {colony_hours:.2f} hours")

    print("\nTradeoffs:")
    for action in selected:
        print("-", action["action_id"], action["tradeoff"])

    if colony_hours >= 10:
        print("\nMISSION STATUS: STABILIZED")
    else:
        print("\nMISSION STATUS: INSUFFICIENT")


if __name__ == "__main__":
    calculate_strategy()
