from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exceptions import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_dir="chroma_db"):
        try:
            logger.info("Initialization of Recommandation Pipeline")

            vectorBuilder = VectorStoreBuilder(csv_path="", persist_dir=persist_dir)
            retriever = vectorBuilder.load_vector_store().as_retriever()

            self.recommander = AnimeRecommender(retriever, GROQ_API_KEY, MODEL_NAME)

            logger.info("Pipeline successfuly initialized")

        except Exception as e:
            logger.error(f"Pipeline failed to initialize {str(e)}")
            raise CustomException("Error during pipeline initialization", e)

    def recommend(self, query:str) -> str:
        try:
            logger.info(f"Received a query to process {query}")


            recommandation = self.recommander.get_recommendation(query)

            logger.info("Recommandation generated successfully...")

            return recommandation
        
        except Exception as e:
            logger.error(f"failed to generate recommandation {str(e)}")
            raise CustomException("Error during processing recommandation from query", e)

