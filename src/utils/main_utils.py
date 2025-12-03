import sys
import numpy as np
import pandas as  pd
import yaml
import os
import pickle
from typing import Dict, Tuple

from pandas import DataFrame

from src.constant.traning_pipeline import *
from src.logger import logging
from src.exception import CustomerException

def write_yaml_file(file_path:str,content: object,replace: bool = False) -> None:
    try:
        if replace:
            if os.path.exists(file_path):
                os.remove(file_path)
        os.makedirs(os.path.dirname(file_path),exist_ok=True)
        with open(file_path,"w") as file:
            yaml.dump(content,file)
    except Exception as e:
        raise CustomerException(e,sys)
    
class MainUtils:
    def __init__(self) -> None:
        pass
    def read_yaml_file(self, filename: str) -> dict:
        try:
            with open(filename, "rb") as yaml_file:
                return yaml.safe_load(yaml_file)

        except Exception as e:
            raise CustomerException(e, sys) from e

    def read_schema_config_file(self) -> dict:
        
        try:
            schema_config = self.read_yaml_file(SCHEMA_FILE_PATH)

            return schema_config

        except Exception as e:
            raise CustomerException(e, sys) from e
        
    @staticmethod
    def save_object(file_path: str, obj: object) -> None:
        logging.info("Entered the save_object method of MainUtils class")

        try:
            with open(file_path, "wb") as file_obj:
                pickle.dump(obj, file_obj)

            logging.info("Exited the save_object method of MainUtils class")

        except Exception as e:
            raise CustomerException(e, sys) from e

    
    def save_numpy_array_data(self,file_path:str,array:np.array):

        try:
            dir_path = os.path.dirname(file_path)
            os.makedirs(dir_path,exist_ok=True)
            with open(file_path,"wb") as file_obj:
                np.save(file_obj, array)
        except Exception as e:
            raise CustomerException(e,sys) from e
        
