from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custome_exception import CustomException
logger = get_logger(__name__)
class AnimePipeline:
    def __init__(self, persist_dir: str="chroma_db"):
        try:
            logger.info("Initializing Anime Pipeline...")
            vector_builder = VectorStoreBuilder(csv_path="", persist_dir=persist_dir)
            retriever = vector_builder.load_vector_store().as_retriever()
            self.recommender = AnimeRecommender(retriever, api_key=GROQ_API_KEY, model_name=MODEL_NAME)
            logger.info("Anime Pipeline initialized successfully.")
        except Exception as e:
            logger.error(f"Error initializing Anime Pipeline: {e}")
            raise CustomException("Failed to initialize Anime Pipeline", e)
    def get_recommendation(self, query: str) -> str:
        try:
            logger.info(f"Getting recommendation for query: {query}")
            recommendation = self.recommender.get_recommendation(query)
            logger.info("Recommendation retrieved successfully.")
            return recommendation
        except Exception as e:
            logger.error(f"Error getting recommendation: {e}")
            raise CustomException("Failed to get recommendation", e)