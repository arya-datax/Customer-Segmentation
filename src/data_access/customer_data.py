import sys
from typing import Optional

import numpy as np
import pandas as pd

from src.configuration.mongo_db_connect import MongoDBClient
from src.constant.database import database_name, collection_name
from src.exception import CustomerException


class CustomerData:
    """
    This class helps to export MongoDB records into pandas DataFrames.
    """

    def __init__(self):
        try:
            # Initialize MongoDB client with default database
            self.mongo_client = MongoDBClient(database_name=database_name)

        except Exception as e:
            raise CustomerException(e, sys)

    def export_collection_as_dataframe(
        self,
        collection_name: str,
        database_name: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Export a MongoDB collection as a pandas DataFrame.

        Params
        ------
        collection_name : str  
            Name of the MongoDB collection to load.

        database_name : Optional[str]  
            Custom database. If None, uses the default DB set in MongoDBClient.

        Returns
        -------
        pd.DataFrame
        """

        try:
            # Use default DB inside MongoDBClient if none provided
            if database_name is None:
                collection = self.mongo_client.database[collection_name]
            else:
                collection = self.mongo_client.client[database_name][collection_name]

            # Fetch all documents
            data = list(collection.find())
            df = pd.DataFrame(data)

            # Remove MongoDB internal ID
            if "_id" in df.columns:
                df.drop(columns=["_id"], inplace=True)

            # Replace 'na' strings with NaN
            df.replace({"na": np.nan}, inplace=True)

            return df

        except Exception as e:
            raise CustomerException(e, sys)
