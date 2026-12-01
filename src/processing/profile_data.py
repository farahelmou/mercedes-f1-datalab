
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

def load_lap_times(grand_prix):
    file_path = RAW_DATA_DIR / grand_prix / "lap_times.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def lap_time_to_seconds(time_str):
    minutes, seconds = time_str.split(":")
    return int(minutes) * 60 + float(seconds)


def profile_lap_times(grand_prix):
    lap_times = load_lap_times(grand_prix)

    drivers = {}

    for record in lap_times:
        driver = record["driverId"]
        lap_time = lap_time_to_seconds(record["time"])

        if driver not in drivers:
            drivers[driver] = []

        drivers[driver].append(lap_time)

    print(f"\n========== {grand_prix.upper()} LAP TIMES ==========")

    for driver, times in sorted(drivers.items()):
        print(f"\nDriver: {driver}")
        print(f"Number of laps: {len(times)}")
        print(f"Minimum lap time: {min(times):.3f} seconds")
        print(f"Maximum lap time: {max(times):.3f} seconds")
        print(f"Average lap time: {sum(times) / len(times):.3f} seconds")

def investigate_slowest_laps(grand_prix, limit=10):
    lap_times = load_lap_times(grand_prix)

    slowest_laps = sorted(
        lap_times,
        key=lambda record: lap_time_to_seconds(record["time"]),
        reverse=True
    )

    print(f"\n========== SLOWEST LAPS: {grand_prix.upper()} ==========")

    for record in slowest_laps[:limit]:
        print(
            f"Driver: {record['driverId']:<20} "
            f"Lap: {record['lap']:<5} "
            f"Time: {record['time']:<15} "
            f"Seconds: {lap_time_to_seconds(record['time']):.3f}"
        )

def compare_first_laps(grand_prix):
    lap_times = load_lap_times(grand_prix)

    print(f"\n========== FIRST LAPS COMPARISON: {grand_prix.upper()} ==========")

    selected_drivers = ["zhou", "hamilton", "leclerc", "max_verstappen"]

    for driver in selected_drivers:
        driver_laps = [
            record for record in lap_times
            if record["driverId"] == driver
            and record["lap"] in ["1", "2", "3"]
        ]

        print(f"\nDriver: {driver}")

        for record in sorted(driver_laps, key=lambda x: int(x["lap"])):
            print(
                f"Lap: {record['lap']:<3} "
                f"Time: {record['time']:<12} "
                f"Seconds: {lap_time_to_seconds(record['time']):.3f}"
            )

from statistics import median


def profile_first_three_laps(grand_prix):
    lap_times = load_lap_times(grand_prix)

    print(f"\n========== FIRST THREE LAPS PROFILE: {grand_prix.upper()} ==========")

    for lap_number in ["1", "2", "3"]:
        times = [
            lap_time_to_seconds(record["time"])
            for record in lap_times
            if record["lap"] == lap_number
        ]

        print(f"\nLap {lap_number}")
        print(f"Number of records: {len(times)}")
        print(f"Minimum: {min(times):.3f} seconds")
        print(f"Median: {median(times):.3f} seconds")
        print(f"Maximum: {max(times):.3f} seconds")

def investigate_missing_lap_records(grand_prix, lap_number):
    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    race = next(
        race for race in races
        if race["raceName"] == "Monaco Grand Prix"
    )

    race_drivers = {
        result["Driver"]["driverId"]: result["status"]
        for result in race["Results"]
    }

    lap_times = load_lap_times(grand_prix)

    recorded_drivers = {
        record["driverId"]
        for record in lap_times
        if record["lap"] == str(lap_number)
    }

    missing_drivers = set(race_drivers) - recorded_drivers

    print(f"\n========== MISSING LAP {lap_number} RECORDS ==========")
    print(f"Drivers in race results: {len(race_drivers)}")
    print(f"Drivers with lap records: {len(recorded_drivers)}")
    print(f"Drivers without lap records: {len(missing_drivers)}")

    for driver in sorted(missing_drivers):
        print(
            f"Driver: {driver:<20} "
            f"Race status: {race_drivers[driver]}"
        )

def inspect_pit_stop_durations(grand_prix):
    file_path = RAW_DATA_DIR / grand_prix / "pit_stops.json"

    with open(file_path, "r", encoding="utf-8") as file:
        pit_stops = json.load(file)

    durations = [record["duration"] for record in pit_stops]

    print(f"\n========== {grand_prix.upper()} PIT STOP DURATIONS ==========")
    print("Total pit stops:", len(durations))
    print("First 10 durations:", durations[:10])

    colon_values = [
        duration for duration in durations
        if ":" in duration
    ]

    print("Durations containing ':' :", len(colon_values))
    print("Examples:", colon_values[:10])

def pit_duration_to_seconds(duration):
    if ":" in duration:
        minutes, seconds = duration.split(":")
        return int(minutes) * 60 + float(seconds)

    return float(duration)

def profile_pit_stops(grand_prix):
    file_path = RAW_DATA_DIR / grand_prix / "pit_stops.json"

    with open(file_path, "r", encoding="utf-8") as file:
        pit_stops = json.load(file)

    # Convertir les durées en secondes et regrouper par pilote
    drivers = {}

    for record in pit_stops:
        driver = record["driverId"]
        duration = pit_duration_to_seconds(record["duration"])

        if driver not in drivers:
            drivers[driver] = []

        drivers[driver].append(duration)

    # Statistiques globales
    all_durations = [
        pit_duration_to_seconds(record["duration"])
        for record in pit_stops
    ]

    print(f"\n========== {grand_prix.upper()} PIT STOP PROFILE ==========")
    print("Total pit stops:", len(pit_stops))
    print("Number of drivers:", len(drivers))
    print("Minimum duration:", round(min(all_durations), 3), "seconds")
    print("Maximum duration:", round(max(all_durations), 3), "seconds")
    print("Average duration:", round(sum(all_durations) / len(all_durations), 3), "seconds")

    # Statistiques par pilote
    print("\n--- PROFILE BY DRIVER ---")

    for driver, durations in sorted(drivers.items()):
        average = sum(durations) / len(durations)

        print(
            f"{driver:20} | "
            f"Stops: {len(durations):2} | "
            f"Min: {min(durations):8.3f}s | "
            f"Max: {max(durations):8.3f}s | "
            f"Average: {average:8.3f}s"
        )

def investigate_long_pit_stops(grand_prix, threshold=30):
    file_path = RAW_DATA_DIR / grand_prix / "pit_stops.json"

    with open(file_path, "r", encoding="utf-8") as file:
        pit_stops = json.load(file)

    unusual_stops = []

    for record in pit_stops:
        duration_seconds = pit_duration_to_seconds(record["duration"])

        if duration_seconds > threshold:
            unusual_stops.append({
                "driver": record["driverId"],
                "lap": record["lap"],
                "stop": record["stop"],
                "time": record["time"],
                "original_duration": record["duration"],
                "duration_seconds": duration_seconds
            })

    unusual_stops.sort(
        key=lambda record: record["duration_seconds"],
        reverse=True
    )

    print(f"\n========== {grand_prix.upper()} LONG PIT STOPS ==========")
    print("Number of unusual stops:", len(unusual_stops))

    for stop in unusual_stops:
        print(
            f"Driver: {stop['driver']:20} | "
            f"Lap: {stop['lap']:3} | "
            f"Stop: {stop['stop']} | "
            f"Time: {stop['time']} | "
            f"Duration: {stop['original_duration']} "
            f"({stop['duration_seconds']:.3f}s)"
        )

def analyze_missing_values(records, fields):
    total_records = len(records)

    print("\n========== MISSING VALUES ANALYSIS ==========")
    print("Total records:", total_records)

    for field in fields:
        missing_keys = 0
        null_values = 0
        empty_values = 0

        for record in records:
            if field not in record:
                missing_keys += 1
            elif record[field] is None:
                null_values += 1
            elif record[field] == "":
                empty_values += 1

        total_missing = missing_keys + null_values + empty_values
        missing_rate = (total_missing / total_records) * 100

        print(f"\nField: {field}")
        print("Missing keys:", missing_keys)
        print("Null values:", null_values)
        print("Empty values:", empty_values)
        print("Total missing:", total_missing)
        print("Missing rate:", round(missing_rate, 2), "%")

def investigate_missing_race_results():
    results = load_race_results()

    analyze_missing_values(
        results,
        fields=["FastestLap", "Time"]
    )

def investigate_missing_context():
    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    fields = ["FastestLap", "Time"]

    for field in fields:
        missing_by_status = {}
        missing_records = []

        for race in races:
            for result in race.get("Results", []):
                if field not in result:
                    status = result.get("status", "Unknown")
                    driver = result.get("Driver", {}).get(
                        "driverId", "Unknown"
                    )

                    missing_by_status[status] = (
                        missing_by_status.get(status, 0) + 1
                    )

                    missing_records.append({
                        "race": race.get("raceName", "Unknown"),
                        "driver": driver,
                        "status": status
                    })

        print(f"\n========== MISSING {field.upper()} ==========")
        print("Missing records:", len(missing_records))

        print("\n--- Distribution by status ---")
        for status, count in sorted(missing_by_status.items()):
            print(f"{status:20} | {count}")

        print("\n--- Missing records details ---")
        for record in missing_records:
            print(
                f"Race: {record['race']:25} | "
                f"Driver: {record['driver']:20} | "
                f"Status: {record['status']}"
            )

def analyze_missing_rate_by_status():
    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    results = [
        result
        for race in races
        for result in race.get("Results", [])
    ]

    fields = ["FastestLap", "Time"]

    for field in fields:
        status_stats = {}

        for result in results:
            status = result.get("status", "Unknown")

            if status not in status_stats:
                status_stats[status] = {
                    "total": 0,
                    "missing": 0
                }

            status_stats[status]["total"] += 1

            if field not in result:
                status_stats[status]["missing"] += 1

        print(f"\n========== {field.upper()} MISSING RATE BY STATUS ==========")

        for status, stats in sorted(status_stats.items()):
            total = stats["total"]
            missing = stats["missing"]
            present = total - missing
            rate = (missing / total) * 100

            print(
                f"{status:20} | "
                f"Total: {total:3} | "
                f"Present: {present:3} | "
                f"Missing: {missing:3} | "
                f"Missing rate: {rate:6.2f}%"
            )

def detect_race_result_duplicates():
    file_path = RAW_DATA_DIR / "race_results.json"

    with open(file_path, "r", encoding="utf-8") as file:
        races = json.load(file)

    results = []

    for race in races:
        for result in race.get("Results", []):
            results.append({
                "season": race["season"],
                "round": race["round"],
                "raceName": race["raceName"],
                "driverId": result["Driver"]["driverId"],
                "position": result["position"]
            })

    # 1. Exact duplicate detection
    seen_records = set()
    exact_duplicates = []

    for record in results:
        record_key = tuple(record.items())

        if record_key in seen_records:
            exact_duplicates.append(record)
        else:
            seen_records.add(record_key)

    # 2. Business key duplicate detection
    seen_business_keys = set()
    business_duplicates = []

    for record in results:
        business_key = (
            record["season"],
            record["round"],
            record["driverId"]
        )

        if business_key in seen_business_keys:
            business_duplicates.append(record)
        else:
            seen_business_keys.add(business_key)

    print("\n========== RACE RESULTS DUPLICATE DETECTION ==========")
    print("Total records:", len(results))
    print("Exact duplicates:", len(exact_duplicates))
    print("Business key duplicates:", len(business_duplicates))

    if exact_duplicates:
        print("\n--- Exact duplicates ---")
        for record in exact_duplicates:
            print(record)

    if business_duplicates:
        print("\n--- Business key duplicates ---")
        for record in business_duplicates:
            print(record)

def detect_lap_time_duplicates():
    grand_prix_list = ["bahrain", "monaco", "abu_dhabi"]

    seen_keys = set()
    duplicates = []
    total_records = 0

    for grand_prix in grand_prix_list:

        file_path = (
            RAW_DATA_DIR / grand_prix / "lap_times.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        for record in records:
            total_records += 1

            driver_id = record.get("driverId")
            lap = record.get("lap")

            if driver_id is None or lap is None:
                continue

            business_key = (grand_prix, driver_id, lap)

            if business_key in seen_keys:
                duplicates.append({
                    "grand_prix": grand_prix,
                    "driverId": driver_id,
                    "lap": lap
                })
            else:
                seen_keys.add(business_key)

    print("\n========== LAP TIMES DUPLICATE DETECTION ==========")
    print("Total records:", total_records)
    print("Unique business keys:", len(seen_keys))
    print("Business key duplicates:", len(duplicates))

    if duplicates:
        print("\n--- Duplicate records ---")
        for duplicate in duplicates:
            print(duplicate)

def detect_pit_stop_duplicates():
    grand_prix_list = ["bahrain", "monaco", "abu_dhabi"]

    seen_keys = set()
    duplicates = []
    total_records = 0
    incomplete_keys = 0

    for grand_prix in grand_prix_list:

        file_path = (
            RAW_DATA_DIR / grand_prix / "pit_stops.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        for record in records:
            total_records += 1

            driver_id = record.get("driverId")
            stop = record.get("stop")

            if driver_id is None or stop is None:
                incomplete_keys += 1
                continue

            business_key = (grand_prix, driver_id, stop)

            if business_key in seen_keys:
                duplicates.append({
                    "grand_prix": grand_prix,
                    "driverId": driver_id,
                    "stop": stop
                })
            else:
                seen_keys.add(business_key)

    print("\n========== PIT STOPS DUPLICATE DETECTION ==========")
    print("Total records:", total_records)
    print("Unique business keys:", len(seen_keys))
    print("Business key duplicates:", len(duplicates))
    print("Incomplete keys:", incomplete_keys)

    if duplicates:
        print("\n--- Duplicate records ---")
        for duplicate in duplicates:
            print(duplicate)

def validate_race_result_numeric_fields():

    results = load_race_results()

    numeric_fields = ["grid", "laps", "points", "position"]

    print("\n========== RACE RESULTS NUMERIC VALIDATION ==========")
    print("Total records:", len(results))

    for field in numeric_fields:

        invalid_values = []

        for result in results:

            value = result.get(field)

            try:
                numeric_value = float(value)

                if numeric_value < 0:
                    invalid_values.append(value)

            except (TypeError, ValueError):
                invalid_values.append(value)

        print(f"\nField: {field}")
        print("Invalid values:", len(invalid_values))

        if invalid_values:
            print("Examples:", invalid_values[:10])

def validate_race_result_integer_fields():

    results = load_race_results()

    integer_fields = ["grid", "laps", "position"]

    print("\n========== RACE RESULTS INTEGER VALIDATION ==========")

    for field in integer_fields:

        invalid_values = []

        for result in results:

            value = result.get(field)

            try:
                numeric_value = float(value)

                if not numeric_value.is_integer():
                    invalid_values.append(value)

            except (TypeError, ValueError):
                invalid_values.append(value)

        print(f"\nField: {field}")
        print("Non-integer values:", len(invalid_values))

        if invalid_values:
            print("Examples:", invalid_values[:10])

def validate_race_result_business_rules():

    results = load_race_results()

    print("\n========== RACE RESULTS BUSINESS RULE VALIDATION ==========")

    rules = {
        "grid": lambda value: value >= 0,
        "laps": lambda value: value >= 0,
        "points": lambda value: value >= 0,
        "position": lambda value: value > 0
    }

    for field, rule in rules.items():

        invalid_records = []

        for result in results:

            try:
                value = float(result[field])

                if not rule(value):
                    invalid_records.append({
                        "driver": result["Driver"]["driverId"],
                        "value": result[field],
                        "status": result["status"]
                    })

            except (KeyError, TypeError, ValueError):
                invalid_records.append({
                    "driver": result.get("Driver", {}).get("driverId"),
                    "value": result.get(field),
                    "status": result.get("status")
                })

        print(f"\nField: {field}")
        print("Business rule violations:", len(invalid_records))

        if invalid_records:
            print("Examples:", invalid_records[:10])



def validate_position_consistency():

    results = load_race_results()

    expected_text_by_status = {
        "Retired": "R",
        "Did not start": "W",
        "Disqualified": "D"
    }

    inconsistent_records = []

    for result in results:

        position = result.get("position")
        position_text = result.get("positionText")
        status = result.get("status")

        try:
            numeric_position_text = int(position_text)
            
            # Case 1: positionText is numeric
            if int(position) != numeric_position_text:
                inconsistent_records.append(result)

        except (ValueError, TypeError):

            # Case 2: positionText is a special code
            expected_text = expected_text_by_status.get(status)

            if expected_text is None or position_text != expected_text:
                inconsistent_records.append(result)

    print("\n========== POSITION CONSISTENCY VALIDATION ==========")
    print("Total records:", len(results))
    print("Inconsistent records:", len(inconsistent_records))

    for result in inconsistent_records[:10]:
        print({
            "driver": result.get("Driver", {}).get("driverId"),
            "position": result.get("position"),
            "positionText": result.get("positionText"),
            "status": result.get("status")
        })

def validate_driver_references():

    # Load the driver reference dataset
    drivers_file = RAW_DATA_DIR / "drivers.json"

    with open(drivers_file, "r", encoding="utf-8") as file:
        drivers = json.load(file)

    # Build the set of known driver IDs
    known_driver_ids = {
        driver.get("driverId")
        for driver in drivers
        if driver.get("driverId") is not None
    }

    # Load race results
    results = load_race_results()

    # Extract driver IDs from race results
    result_driver_ids = {
        result.get("Driver", {}).get("driverId")
        for result in results
        if result.get("Driver", {}).get("driverId") is not None
    }

    # Find references to unknown drivers
    unknown_driver_ids = result_driver_ids - known_driver_ids

    print("\n========== DRIVER REFERENTIAL INTEGRITY ==========")
    print("Drivers in reference dataset:", len(known_driver_ids))
    print("Drivers in race results:", len(result_driver_ids))
    print("Unknown driver references:", len(unknown_driver_ids))

    if unknown_driver_ids:
        print("Unknown drivers:", sorted(unknown_driver_ids))
    else:
        print("All driver references are valid.")


def validate_constructor_references():

    # Load constructor reference dataset
    constructors_file = RAW_DATA_DIR / "constructors.json"

    with open(constructors_file, "r", encoding="utf-8") as file:
        constructors = json.load(file)

    # Build known constructor IDs
    known_constructor_ids = {
        constructor.get("constructorId")
        for constructor in constructors
        if constructor.get("constructorId") is not None
    }

    # Load race results
    results = load_race_results()

    # Extract constructor IDs from race results
    result_constructor_ids = {
        result.get("Constructor", {}).get("constructorId")
        for result in results
        if result.get("Constructor", {}).get("constructorId") is not None
    }

    # Find unknown references
    unknown_constructor_ids = (
        result_constructor_ids - known_constructor_ids
    )

    print("\n========== CONSTRUCTOR REFERENTIAL INTEGRITY ==========")
    print("Constructors in reference dataset:", len(known_constructor_ids))
    print("Constructors in race results:", len(result_constructor_ids))
    print("Unknown constructor references:", len(unknown_constructor_ids))

    if unknown_constructor_ids:
        print("Unknown constructors:", sorted(unknown_constructor_ids))
    else:
        print("All constructor references are valid.")


def validate_lap_time_driver_references():

    drivers_file = RAW_DATA_DIR / "drivers.json"

    with open(drivers_file, "r", encoding="utf-8") as file:
        drivers = json.load(file)

    known_driver_ids = {
        driver.get("driverId")
        for driver in drivers
        if driver.get("driverId") is not None
    }

    grand_prix_list = ["bahrain", "monaco", "abu_dhabi"]

    unknown_references = []

    total_records = 0

    for grand_prix in grand_prix_list:

        file_path = (
            RAW_DATA_DIR / grand_prix / "lap_times.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        for record in records:

            total_records += 1

            driver_id = record.get("driverId")

            if driver_id not in known_driver_ids:
                unknown_references.append({
                    "grand_prix": grand_prix,
                    "driverId": driver_id,
                    "lap": record.get("lap")
                })

    print("\n========== LAP TIMES DRIVER REFERENTIAL INTEGRITY ==========")
    print("Total records:", total_records)
    print("Known drivers:", len(known_driver_ids))
    print("Unknown references:", len(unknown_references))

    if unknown_references:
        for reference in unknown_references[:10]:
            print(reference)
    else:
        print("All lap time driver references are valid.")

def validate_pit_stop_driver_references():

    drivers_file = RAW_DATA_DIR / "drivers.json"

    with open(drivers_file, "r", encoding="utf-8") as file:
        drivers = json.load(file)

    known_driver_ids = {
        driver.get("driverId")
        for driver in drivers
        if driver.get("driverId") is not None
    }

    grand_prix_list = ["bahrain", "monaco", "abu_dhabi"]

    unknown_references = []
    total_records = 0

    for grand_prix in grand_prix_list:

        file_path = (
            RAW_DATA_DIR / grand_prix / "pit_stops.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        for record in records:

            total_records += 1

            driver_id = record.get("driverId")

            if driver_id not in known_driver_ids:
                unknown_references.append({
                    "grand_prix": grand_prix,
                    "driverId": driver_id,
                    "lap": record.get("lap")
                })

    print("\n========== PIT STOPS DRIVER REFERENTIAL INTEGRITY ==========")
    print("Total records:", total_records)
    print("Unknown references:", len(unknown_references))

    if unknown_references:
        for reference in unknown_references:
            print(reference)
    else:
        print("All pit stop driver references are valid.")

def validate_race_references():

    races_file = RAW_DATA_DIR / "races.json"

    with open(races_file, "r", encoding="utf-8") as file:
        races = json.load(file)

    known_race_keys = {
        (race.get("season"), race.get("round"))
        for race in races
    }

    results_file = RAW_DATA_DIR / "race_results.json"

    with open(results_file, "r", encoding="utf-8") as file:
        race_results = json.load(file)

    result_race_keys = {
        (race.get("season"), race.get("round"))
        for race in race_results
    }

    unknown_references = result_race_keys - known_race_keys

    print("\n========== RACE RESULTS → RACES REFERENTIAL INTEGRITY ==========")
    print("Races in reference dataset:", len(known_race_keys))
    print("Races in race results:", len(result_race_keys))
    print("Unknown race references:", len(unknown_references))

    if unknown_references:
        print("Unknown races:", sorted(unknown_references))
    else:
        print("All race references are valid.")

def validate_circuit_references():

    circuits_file = RAW_DATA_DIR / "circuits.json"

    with open(circuits_file, "r", encoding="utf-8") as file:
        circuits = json.load(file)

    known_circuit_ids = {
        circuit.get("circuitId")
        for circuit in circuits
        if circuit.get("circuitId") is not None
    }

    races_file = RAW_DATA_DIR / "races.json"

    with open(races_file, "r", encoding="utf-8") as file:
        races = json.load(file)

    race_circuit_ids = {
        race.get("Circuit", {}).get("circuitId")
        for race in races
        if race.get("Circuit", {}).get("circuitId") is not None
    }

    unknown_references = race_circuit_ids - known_circuit_ids

    print("\n========== RACES → CIRCUITS REFERENTIAL INTEGRITY ==========")
    print("Circuits in reference dataset:", len(known_circuit_ids))
    print("Circuits referenced by races:", len(race_circuit_ids))
    print("Unknown circuit references:", len(unknown_references))

    if unknown_references:
        print("Unknown circuits:", sorted(unknown_references))
    else:
        print("All circuit references are valid.")

def validate_reference_uniqueness():

    reference_configs = {
        "Drivers": ("drivers.json", ["driverId"]),
        "Constructors": ("constructors.json", ["constructorId"]),
        "Circuits": ("circuits.json", ["circuitId"]),
        "Races": ("races.json", ["season", "round"])
    }

    print("\n========== REFERENCE KEY UNIQUENESS ==========")

    for label, (filename, key_fields) in reference_configs.items():

        file_path = RAW_DATA_DIR / filename

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        keys = [
            tuple(record.get(field) for field in key_fields)
            for record in records
        ]

        duplicate_count = len(keys) - len(set(keys))

        print(f"\n{label}")
        print("Total records:", len(records))
        print("Unique keys:", len(set(keys)))
        print("Duplicate keys:", duplicate_count)

        if duplicate_count == 0:
            print("All reference keys are unique.")
        else:
            print("Duplicate keys detected.")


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
    for grand_prix in ["bahrain", "monaco", "abu_dhabi"]:
        profile_lap_times(grand_prix)
    investigate_slowest_laps("monaco")
    compare_first_laps("monaco")
    profile_first_three_laps("monaco")
    investigate_missing_lap_records("monaco", 1)
    for grand_prix in ["bahrain", "monaco", "abu_dhabi"]:
        inspect_pit_stop_durations(grand_prix)
    for grand_prix in ["bahrain", "monaco", "abu_dhabi"]:
        profile_pit_stops(grand_prix)
    for grand_prix in ["bahrain", "monaco", "abu_dhabi"]:
        investigate_long_pit_stops(grand_prix)
    investigate_missing_race_results()
    investigate_missing_context()
    analyze_missing_rate_by_status()
    detect_race_result_duplicates()
    detect_lap_time_duplicates()
    detect_pit_stop_duplicates()
    validate_race_result_numeric_fields()
    validate_race_result_integer_fields()
    validate_race_result_business_rules()
    validate_position_consistency()
    validate_driver_references()
    validate_constructor_references()
    validate_lap_time_driver_references()
    validate_pit_stop_driver_references()
    validate_race_references()
    validate_circuit_references()
    validate_reference_uniqueness()


if __name__ == "__main__":
    main()
