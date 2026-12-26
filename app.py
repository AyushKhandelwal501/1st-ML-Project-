from src.mlproject.logger import logging
from src.mlproject.exception import CustomException
import sys

if __name__=="__main__":
    logging.info("Starting the application")
    logging.info("Application is running")
    logging.info("Application is completed")

    try:
        a=1/0
    except Exception as e:
        logging.info("Divide by zero exception occured")
        raise CustomException(e,sys)