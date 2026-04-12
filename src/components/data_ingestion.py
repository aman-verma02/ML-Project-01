'''
Data ingestion is the process of:
collecting, loading, and preparing raw data from different sources into your ML pipeline
Think of it as the entry point of data into your project.
🧠 Why do we use Data Ingestion in ML projects?
In real projects, data is not sitting nicely in one CSV. It can come from:

databases
APIs
cloud storage
multiple files
real-time streams

👉 So we create a data ingestion module to handle all this in a clean, reusable way.
1. 📥 Reading data
2. 🧹 Basic validation / checks
3. 🔀 Train-test split
4. 💾 Saving processed data

🎯 Main Purpose (in simple words)
👉 To standardize how data enters your ML pipeline

Without it:
Your code becomes messy ❌
Data loading logic gets repeated ❌
Hard to debug ❌

With it:
Clean structure ✅
Reusable code ✅
Easy pipeline automation ✅
'''





import os 
import sys
from src.exception import CustomException
from src.logger import logging
import pandas as pd

from sklearn.model_selection import train_test_split
from dataclasses import dataclass
from src.components.data_transformation import DataTransformation
from src.components.data_transformation import DataTransformationConfig
from src.components.model_trainer import ModelTrainerConfig
from src.components.model_trainer import ModelTrainer


@dataclass
class DataIngestionConfig:
    train_data_path: str= os.path.join('artifacts', 'train.csv')
    test_data_path: str= os.path.join('artifacts', 'test.csv')
    raw_data_path: str=os.path.join('artifacts', 'data.csv')


class DataIngestion:
    def __init__(self): 
        self.ingestion_config = DataIngestionConfig()


    def initiate_data_ingestion(self):
        logging.info("Entered the data ingestion method or component")
        try: 

            # Retrival of Data
            df = pd.read_csv('notebook/data/stud.csv')

            logging.info('Read the dataset as dataframe')

            os.makedirs(os.path.dirname(self.ingestion_config.train_data_path), exist_ok=True)
            df.to_csv(self.ingestion_config.raw_data_path, index=False, header=True)

            logging.info("Train Test split initiated")

            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)                                                          

            train_set.to_csv(self.ingestion_config.train_data_path, index= False, header=True)
            test_set.to_csv(self.ingestion_config.test_data_path, index= False, header=True)

            logging.info("Ingestion of the data is completed")

            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path
            )

            
        except Exception as e: 
            raise CustomException(e, sys)
            
if __name__ == "__main__":
    obj = DataIngestion()
    train_data , test_data  = obj.initiate_data_ingestion()

    data_transformation = DataTransformation()
    train_arr, test_arr, _ = data_transformation.initiate_data_transformation(train_data, test_data)

    ModelTrainerConfig = ModelTrainer()
    print(ModelTrainerConfig.initiate_model_trainer(train_arr, test_arr))