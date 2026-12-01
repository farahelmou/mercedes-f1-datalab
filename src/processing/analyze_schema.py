
import json
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = BASE_DIR / "data" / "raw" / "2024"


def analyze_structure(data, path="$", schema=None):

    if schema is None:
        schema = defaultdict(set)

    if isinstance(data, dict):
        schema[path].add("object")

        for key, value in data.items():
            child_path = f"{path}.{key}"
            analyze_structure(value, child_path, schema)

    elif isinstance(data, list):
        schema[path].add("array")

        for item in data:
            analyze_structure(item, f"{path}[]", schema)

    else:
        schema[path].add(type(data).__name__)

    return schema


def analyze_file(filename):

    file_path = RAW_DATA_DIR / filename

    print(f"\n{'=' * 60}")
    print(f"FILE: {filename}")
    print("=" * 60)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    schema = analyze_structure(data)

    for path, types in sorted(schema.items()):
        print(f"{path:<55} {', '.join(sorted(types))}")

def report_field_presence(records, label):

    print(f"\n{'=' * 60}")
    print(f"FIELD PRESENCE: {label}")
    print("=" * 60)

    total_records = len(records)

    all_fields = set()

    for record in records:
        if isinstance(record, dict):
            all_fields.update(record.keys())

    for field in sorted(all_fields):

        present = sum(
            1 for record in records
            if isinstance(record, dict) and field in record
        )

        missing = total_records - present

        print(
            f"{field:<25} "
            f"Present: {present}/{total_records} | "
            f"Missing: {missing}/{total_records}"
        )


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
        analyze_file(filename)
    
    with open(RAW_DATA_DIR / "races.json", "r", encoding="utf-8") as file:
        races = json.load(file)

    report_field_presence(races, "races.json")

    with open(RAW_DATA_DIR / "race_results.json", "r", encoding="utf-8") as file:
        race_results = json.load(file)

    individual_results = [
        result
        for race in race_results
        for result in race.get("Results", [])
    ]

    report_field_presence(individual_results, "Individual race results")

if __name__ == "__main__":
    main()
