import sqlite3
import json
from src.snack_model import Snack

class SugarPipeline:
    def __init__(self, raw_db='food_rawdata.sqlite', map_db='Mapping.sqlite'):
        self.raw_db = raw_db
        self.map_db = map_db
        self._setup_map_db()

    def _setup_map_db(self):
        """Sets up the 'Silver' table for clean, processed data."""
        conn = sqlite3.connect(self.map_db)
        conn.execute('''CREATE TABLE IF NOT EXISTS SnackSugarAnalysis 
                        (name TEXT, sugar_content REAL)''')
        conn.commit()
        conn.close()

    def run(self, target_count=100):
        """Extracts raw JSON, cleans it with the Snack model, and saves to SQL."""
        raw_conn = sqlite3.connect(self.raw_db)
        map_conn = sqlite3.connect(self.map_db)
        
        rows = raw_conn.execute('SELECT json_text FROM Products').fetchall()
        count = 0

        for row in rows:
            data = json.loads(row[0])
            for item in data.get('products', []):
                if count >= target_count: break
                snack = Snack(item)
                
                # SAFETY CHECK: Make sure snack.clean_name is not None
                if snack.clean_name:
                    name_lower = snack.clean_name.lower()
                    
                    # Filter out the "sugar ingots" we discussed
                    if "sugar" in name_lower or "ingot" in name_lower:
                        continue

                    if snack.is_valid:
                        map_conn.execute('INSERT INTO SnackSugarAnalysis VALUES (?, ?)', 
                                         (snack.clean_name, snack.sugar_100g))
                        count += 1
                        print(f"[{count}/{target_count}] Processed: {snack.clean_name}")
                else:
                    print("Skipping a snack with no name found in the data.")
            
            if count >= target_count: break
            
        map_conn.commit()
        raw_conn.close()
        map_conn.close()