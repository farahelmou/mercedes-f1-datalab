
import json
import time
import requests
from pathlib import Path

from jolpica_client import JolpicaClient


# ==========================================
# 1. CONFIGURATION
# ==========================================

SEASON = 2024
LIMIT = 100

BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = BASE_DIR / "data" / "raw" / str(SEASON)

GRANDS_PRIX = {
    "bahrain": 1,
    "monaco": 8,
    "abu_dhabi": 24
}


# ==========================================
# 2. SAVE JSON DATA
# ==========================================

def save_json(data, output_path):

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Saved: {output_path}")



# ==========================================
# 3. COLLECT PAGINATED NESTED DATA
# ==========================================

def collect_endpoint(client, endpoint, nested_key):

    all_records = []
    offset = 0
    total = None

    while total is None or offset < total:

        print(f"Requesting offset={offset}...")

        # Retry only the failed page
        for attempt in range(5):

            try:
                data = client.get(
                    endpoint,
                    params={
                        "limit": LIMIT,
                        "offset": offset
                    }
                )

                break

            except requests.exceptions.HTTPError as error:

                if error.response is None or error.response.status_code != 429:
                    raise

                wait_time = 15 * (2 ** attempt)

                print(f"Rate limit reached. Waiting {wait_time}s...")

                time.sleep(wait_time)

        else:
            raise RuntimeError(
                f"Failed to collect {endpoint} at offset {offset}"
            )

        mr_data = data["MRData"]
        total = int(mr_data["total"])

        races = mr_data["RaceTable"]["Races"]

        for race in races:

            nested_records = race.get(nested_key, [])

            if nested_key == "Laps":

                # Extract individual driver lap timings
                for lap in nested_records:

                    for timing in lap.get("Timings", []):

                        all_records.append({
                            "lap": lap["number"],
                            **timing
                        })

            else:

                all_records.extend(nested_records)

        print(f"Records collected so far: {len(all_records)}")

        offset += LIMIT

        if offset < total:
            time.sleep(2)

    return all_records


# ==========================================
# 4. COLLECT DETAILED GP DATA
# ==========================================

def collect_detailed_data(client):

    for gp_name, round_number in GRANDS_PRIX.items():

        print(f"\n========== {gp_name.upper()} ==========")

        gp_dir = RAW_DATA_DIR / gp_name

        endpoints = {
            "lap_times": f"{SEASON}/{round_number}/laps",
            "pit_stops": f"{SEASON}/{round_number}/pitstops"
        }

        for filename, endpoint in endpoints.items():

            print(f"\nCollecting {filename}...")

            nested_key = {
                    "lap_times": "Laps",
                    "pit_stops": "PitStops"
            }[filename]

            records = collect_endpoint(
                client,
                endpoint,
                nested_key
            )

            output_path = gp_dir / f"{filename}.json"

            save_json(records, output_path)

            print(f"Total records collected: {len(records)}")

            time.sleep(2)


# ==========================================
# 5. MAIN EXECUTION
# ==========================================

def main():

    client = JolpicaClient()

    try:

        collect_detailed_data(client)

        print("\nDetailed data collection completed!")

    finally:

        client.close()


if __name__ == "__main__":
    main()
