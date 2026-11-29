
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

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. SAVE RAW JSON DATA
# ==========================================

def save_json(data, filename):

    output_path = RAW_DATA_DIR / filename

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Saved: {output_path}")


# ==========================================
# 3. COLLECT GENERAL SEASON DATA
# ==========================================

def collect_season_data(client):

    endpoints = {
        "races": f"{SEASON}/races",
        "circuits": f"{SEASON}/circuits",
        "drivers": f"{SEASON}/drivers",
        "constructors": f"{SEASON}/constructors"
    }

    for filename, endpoint in endpoints.items():

        print(f"\nCollecting {filename}...")

        records = client.get_all(
            endpoint,
            limit=LIMIT
        )

        save_json(records, f"{filename}.json")

        print(f"Total records collected: {len(records)}")


# ==========================================
# 4. COLLECT RACE RESULTS
# ==========================================

def collect_race_results(client):

    all_races = []
    total_results = 0

    for round_number in range(1, 25):

        print(f"\nCollecting results for round {round_number}...")

        endpoint = f"{SEASON}/{round_number}/results"

        # Retry mechanism for HTTP 429
        for attempt in range(5):

            try:
                data = client.get(
                    endpoint,
                    params={"limit": LIMIT}
                )

                break

            except requests.exceptions.HTTPError as error:

                if error.response is None or error.response.status_code != 429:
                    raise

                wait_time = 15 * (2 ** attempt)

                print(
                    f"Rate limit reached. "
                    f"Waiting {wait_time} seconds before retry..."
                )

                time.sleep(wait_time)

        else:
            raise RuntimeError(
                f"Could not collect results for round {round_number} "
                "after 5 attempts."
            )

        races = data["MRData"]["RaceTable"]["Races"]

        all_races.extend(races)

        race_results_count = sum(
            len(race.get("Results", []))
            for race in races
        )

        total_results += race_results_count

        print(f"Results collected: {race_results_count}")

        # Save progress after each round
        save_json(all_races, "race_results.json")

        print(f"Total results so far: {total_results}")

        # Avoid sending requests too quickly
        time.sleep(2)

    print(f"\nTotal race results collected: {total_results}")



# ==========================================
# 5. MAIN EXECUTION
# ==========================================

def main():

    client = JolpicaClient()

    try:

        collect_season_data(client)

        collect_race_results(client)

        print("\nSeason data collection completed!")

    finally:

        client.close()


if __name__ == "__main__":
    main()
