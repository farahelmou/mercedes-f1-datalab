
import json
from pathlib import Path
from collections import Counter
from statistics import mean

BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = BASE_DIR / "data" / "raw" / "2024"


def load_race_results():

    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    # Extract individual results from all races
    results = [
        result
        for race in races
        for result in race.get("Results", [])
    ]

    return results


def profile_points(results):

    points = [
        float(result["points"])
        for result in results
        if result.get("points") not in (None, "")
    ]

    print("\n========== POINTS PROFILE ==========")
    print(f"Number of values : {len(points)}")
    print(f"Minimum          : {min(points)}")
    print(f"Maximum          : {max(points)}")
    print(f"Average          : {mean(points):.2f}")


def profile_positions(results):

    positions = Counter(
        result["position"]
        for result in results
        if result.get("position") not in (None, "")
    )

    print("\n========== POSITION DISTRIBUTION ==========")

    for position, count in sorted(
        positions.items(),
        key=lambda item: int(item[0]) if item[0].isdigit() else float("inf")
    ):
        print(f"Position {position:<5} : {count}")


def profile_status(results):

    statuses = Counter(
        result["status"]
        for result in results
        if result.get("status") not in (None, "")
    )

    print("\n========== STATUS DISTRIBUTION ==========")

    for status, count in statuses.most_common():
        print(f"{status:<25} : {count}")


def profile_drivers(results):

    drivers = Counter(
        result["Driver"]["driverId"]
        for result in results
        if result.get("Driver")
    )

    print("\n========== DRIVER PARTICIPATION ==========")

    for driver, count in drivers.most_common():
        print(f"{driver:<20} : {count}")


def profile_constructors(results):

    constructors = Counter(
        result["Constructor"]["constructorId"]
        for result in results
        if result.get("Constructor")
    )

    print("\n========== CONSTRUCTOR PARTICIPATION ==========")

    for constructor, count in constructors.most_common():
        print(f"{constructor:<20} : {count}")

def investigate_race_counts():

    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    print("\n========== RESULTS PER RACE ==========")

    for race in races:

        results = race.get("Results", [])

        constructors = Counter(
            result["Constructor"]["constructorId"]
            for result in results
            if result.get("Constructor")
        )

        print(
            f"\n{race['raceName']}: "
            f"{len(results)} individual results"
        )

        if len(results) != 20:
            print("  CONSTRUCTORS:", dict(constructors))
def investigate_australia():
    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    australian_gp = next(
        race for race in races
        if race["raceName"] == "Australian Grand Prix"
    )

    print("\n========== AUSTRALIAN GP INVESTIGATION ==========")

    for result in australian_gp["Results"]:
        driver = result["Driver"]["driverId"]
        constructor = result["Constructor"]["constructorId"]

        print(
            f"Driver: {driver:<20} "
            f"Constructor: {constructor:<12} "
            f"Grid: {result['grid']:<5} "
            f"Status: {result['status']}"
        )

def main():

    results = load_race_results()

    print("========== DATASET OVERVIEW ==========")
    print(f"Total individual results : {len(results)}")

    profile_points(results)
    profile_positions(results)
    profile_status(results)
    profile_drivers(results)
    profile_constructors(results)
    investigate_race_counts()
    investigate_australia()

if __name__ == "__main__":
    main()
