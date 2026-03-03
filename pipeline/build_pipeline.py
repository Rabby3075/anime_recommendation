from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custome_exception import CustomException
logger = get_logger(__name__)
def main():
    try:
        logger.info("Starting Anime Recommender Pipeline...")
        # Step 1: Load and preprocess data
        data_loader = AnimeDataLoader(original_data="data/anime_with_synopsis.csv", processed_data="data/processed_anime.csv")
        preocessed_csv = data_loader.load_and_process()
        logger.info("Data loaded and preprocessed successfully.")
        # Step 2: Build and save vector store
        vector_builder = VectorStoreBuilder(csv_path=preocessed_csv)
        vector_builder.build_and_save_vector_store()
        logger.info("Vector store built and saved successfully.")
    except Exception as e:
        logger.error(f"Error in Anime Recommender Pipeline: {e}")
        raise CustomException("Failed to execute Anime Recommender Pipeline", e)
if __name__ == "__main__":
    main()