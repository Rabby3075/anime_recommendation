import pandas as pd

class AnimeDataLoader:
    def __init__(self, original_data:str, processed_data:str):
        self.original_data = original_data
        self.processed_data = processed_data

    def load_and_process(self):
        # Load the original dataset
        df = pd.read_csv(self.original_data, encoding='utf-8', on_bad_lines='skip').dropna()
        required_columns = {"Name","Genres","sypnopsis"}
        missing = required_columns - set(df.columns)
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        df['combined_info'] = (
            "Title: " + df["Name"] + "..Overview: " + df["sypnopsis"] + "Genres: " + df["Genres"]
        ) #example of combined info: Title: Naruto..Overview: Naruto Uzumaki is a young ninja with a sealed demon fox spirit within him. He dreams of becoming the strongest ninja and leading his village, but faces many challenges along the way. Genres: Action, Adventure, Fantasy
        # Save the processed data to a new CSV file and remove others
        df[["combined_info"]].to_csv(self.processed_data, index=False, encoding='utf-8')
        return self.processed_data

# if __name__ == "__main__":
#     loader = AnimeDataLoader("data/anime_with_synopsis.csv", "data/processed_anime.csv")
#     processed_file = loader.load_and_process()
#     print(f"Processed data saved to: {processed_file}")