import logging
from utils.logger import logger

logger.info("Logging into application")

logging.basicConfig(
    filename="logs/framework.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


logger = logging.getLogger(__name__)