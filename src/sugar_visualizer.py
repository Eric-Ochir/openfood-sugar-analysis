import sqlite3
import matplotlib.pyplot as plt

class SugarVisualizer:
    def __init__(self, db_path='Mapping.sqlite'):
        self.db_path = db_path

    def plot_top_sugar_snacks(self):
        """Queries the database and builds a bar chart."""
        conn = sqlite3.connect(self.db_path)
        # Grab the top 15 sugariest snacks
        query = "SELECT name, sugar_content FROM SnackSugarAnalysis ORDER BY sugar_content DESC LIMIT 10"
        data = conn.execute(query).fetchall()
        conn.close()

        # Separate the names and values for the chart
        names = [d[0] for d in data]
        values = [d[1] for d in data]

        # Matplotlib plotting logic
        plt.figure(figsize=(10, 6))
        plt.barh(names, values, color='salmon')
        plt.xlabel('Sugar per 100g (g)')
        plt.title('Top 10 Sugar-Dense Snacks')
        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.show()