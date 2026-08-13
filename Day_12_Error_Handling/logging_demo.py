import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)

logging.info("TerraNex processing started")
logging.warning("Invoice contains unusual data")
logging.error("Invoice processing failed")