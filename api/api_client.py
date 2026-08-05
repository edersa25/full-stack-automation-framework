import time
import requests


class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json"
        })

    def get(self, endpoint):
        url = f"{self.base_url}{endpoint}"

        for attempt in range(3):
            response = self.session.get(url)

            if response.status_code == 200:
                return response

            time.sleep(2)

        return response