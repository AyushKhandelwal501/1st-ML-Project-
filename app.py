
from src.mlproject.logger import logging
from src.mlproject.exception import CustomException
from src.mlproject.components.data_ingestion import DataIngestion
from src.mlproject.components.data_transformation import DataTransformation
from src.mlproject.components.model_tranier import ModelTrainerConfig, ModelTrainer
import sys


if __name__ == "__main__":

    logging.info("The execution has started")

    try:

        # Data Ingestion
        data_ingestion = DataIngestion()

        train_data_path, test_data_path = (
            data_ingestion.initiate_data_ingestion()
        )

        print("Train Data Path:", train_data_path)
        print("Test Data Path:", test_data_path)

        # Data Transformation
        data_transformation = DataTransformation()

        train_arr, test_arr, preprocessor_path = (
            data_transformation.initiate_data_transformation(
                train_data_path,
                test_data_path
            )
        )

        print("Data Transformation Completed")

        print("Train Array Shape:", train_arr.shape)
        print("Test Array Shape:", test_arr.shape)
        print("Preprocessor Path:", preprocessor_path)

        # Model Training 
        model_trainer = ModelTrainer()
        
        r2_square = model_trainer.initiate_model_trainer(
        train_arr,
        test_arr
)

        print(f"Final R2 Score: {r2_square:.4f}")
        print(f"R2 Percentage: {r2_square * 100:.2f}%")


    except Exception as e:

        logging.info("Custom Exception")
        raise CustomException(e, sys)
