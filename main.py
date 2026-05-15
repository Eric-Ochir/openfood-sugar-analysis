from src.data_fetcher import DataFetcher
from src.sugar_data_pipeline import SugarPipeline
from src.sugar_visualizer import SugarVisualizer

def main():
    # Download raw data from the web
    print("Fetching raw data...")
    fetcher = DataFetcher()
    fetcher.fetch_snacks(pages=0)

    # Clean and filter data
    print("\nRunning the processing pipeline...")
    pipeline = SugarPipeline()
    pipeline.run(target_count=100)

    # Visualize results
    print("\nGenerating top 10 sugary snacks chart...")
    viz = SugarVisualizer()
    viz.plot_top_sugar_snacks()

if __name__ == "__main__":
    main()