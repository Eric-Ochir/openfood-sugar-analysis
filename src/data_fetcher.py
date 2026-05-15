import requests
import sqlite3
import time

class DataFetcher:
    def __init__(self, db_path='food_rawdata.sqlite'):
        self.db_path = db_path
        self._setup_raw_db()

    def _setup_raw_db(self):
        """Creates the 'Bronze' database for raw storage."""
        conn = sqlite3.connect(self.db_path)
        # Storing the json file as a string in database
        conn.execute('CREATE TABLE IF NOT EXISTS Products (json_text TEXT)')
        conn.commit()
        conn.close()

    def fetch_snacks(self, pages=5):
        url = "https://world.openfoodfacts.org/cgi/search.pl"
        headers = {
            'User-Agent': 'SugarAnalysisProject/1.0 (your-email@example.com)'
        }

        for page in range(1, pages + 1):
            params = {
                "action": "process",
                "tagtype_0": "categories",
                "tag_0": "snacks", 
                "json": "true",
                "page": page,
                "page_size": 20
            }
            
            print(f"Requesting page {page}...")
            try:
                response = requests.get(url, params=params, headers=headers, timeout=40)
                
                if response.status_code == 200:
                    data = response.json()
                    if 'products' in data and len(data['products']) > 0:
                        conn = sqlite3.connect(self.db_path)
                        conn.execute('INSERT INTO Products (json_text) VALUES (?)', (response.text,))
                        conn.commit()
                        conn.close()
                        print(f"Successfully saved {len(data['products'])} products from page {page}")
                    else:
                        print(f"Page {page} was received but contained 0 products.")
                else:
                    print(f"API Error: Status {response.status_code}")
                    
            except Exception as e:
                print(f"Connection error on page {page}: {e}")

            time.sleep(10)