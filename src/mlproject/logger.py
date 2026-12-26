import logging 
import os 
from datetime import datetime 

LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
logs_path = os.path.join(os.getcwd(),"logs",LOG_FILE)
os.makedirs(logs_path,exist_ok=True)
LOG_FILE_PATH = os.path.join(logs_path,LOG_FILE)

# Configure the logger (writes to console by default)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(lineno)d %(name)s - %(message)s", 
    filename=LOG_FILE_PATH,
)