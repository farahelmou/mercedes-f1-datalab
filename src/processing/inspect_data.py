
import json
from pathlib import Path


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = BASE_DIR / "data" / "raw" / "2024"


# ==========================================
# 2. DATA INSPECTION FUNCTION
# ==========================================

def inspect_file(filename):

    file_path = RAW_DATA_DIR / filename

    print("\n" + "=" * 70)
    print(f"FILE: {filename}")
    print("=" * 70)

    # Check if the file exists
    if not file_path.exists():
        print("File not found!")
        return

    # Load JSON file
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Identify Python data type
    print("Python type:", type(data).__name__)

    # Analyze list structure
    if isinstance(data, list):

        print("Number of top-level elements:", len(data))

        if data:
            print("First element type:", type(data[0]).__name__)

            if isinstance(data[0], dict):
                print("First element keys:", list(data[0].keys()))

            print("\nFirst element sample:")
            print(json.dumps(
                data[0],
                indent=2,
                ensure_ascii=False
            )[:1000])

    # Analyze dictionary structure
    elif isinstance(data, dict):

        print("Top-level keys:", list(data.keys()))

        print("\nData sample:")
        print(json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        )[:1000])


# ==========================================
# 3. MAIN FUNCTION
# ==========================================

def main():

    files = [
        "races.json",
        "circuits.json",
        "drivers.json",
        "constructors.json",
        "race_results.json",
        "bahrain/lap_times.json",
        "bahrain/pit_stops.json",
        "monaco/lap_times.json",
        "monaco/pit_stops.json",
        "abu_dhabi/lap_times.json",
        "abu_dhabi/pit_stops.json"
    ]

    for filename in files:
        inspect_file(filename)


if __name__ == "__main__":
    main()
