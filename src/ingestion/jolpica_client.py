
import requests


class JolpicaClient:

    BASE_URL = "https://api.jolpi.ca/ergast/f1"

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": "Mercedes-F1-DataLab/1.0"
        })

    def get(self, endpoint, params=None):
        """
        Send a GET request to the Jolpica-F1 API
        and return the response as a Python dictionary.
        """

        url = f"{self.BASE_URL}/{endpoint.strip('/')}/"

        try:
            response = self.session.get(
                url,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as error:
            print(f"API request failed: {error}")
            raise

    def get_all(self, endpoint, limit=100):
        """
        Retrieve all records from an API endpoint
        using automatic pagination.
        """

        all_records = []
        offset = 0

        while True:

            data = self.get(
                endpoint,
                params={
                    "limit": limit,
                    "offset": offset
                }
            )

            mr_data = data["MRData"]

            # Extract the resource key dynamically
            table = next(
                value for key, value in mr_data.items()
                if key.endswith("Table")
            )

            resource_key = next(
                key for key in table
                if key != "season" and key != "round"
            )

            records = table[resource_key]

            all_records.extend(records)

            print(
                f"Retrieved {len(records)} records "
                f"(offset={offset})"
            )

            total = int(mr_data["total"])

            offset += limit

            if offset >= total:
                break

        return all_records

    def close(self):
        self.session.close()
