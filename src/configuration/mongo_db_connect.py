import os
import sys
import certifi
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

from src.constant.database import database_name
from src.constant.env_variable import MONGO_DB_URL_KEY
from src.exception import CustomerException

ca = certifi.where()


class MongoDBClient:
    """MongoDB Client Connection Handler with Singleton pattern"""

    client = None  # Static global client instance

    def __init__(self, database_name: str = database_name) -> None:
        try:
            # Initialize only once (Singleton)
            if MongoDBClient.client is None:
                mongo_db_url = os.getenv(MONGO_DB_URL_KEY)

                if not mongo_db_url:
                    raise Exception(f"Environment variable '{MONGO_DB_URL_KEY}' is missing or empty.")

                # Initialize MongoDB Client with TLS CA certificate
                MongoDBClient.client = MongoClient(
                    mongo_db_url,
                    server_api=ServerApi("1"),
                    tlsCAFile=ca
                )

                # Ping to verify connection
                MongoDBClient.client.admin.command("ping")
                print("🔥 MongoDB connection established successfully.")

            # Assign instance attributes
            self.client = MongoDBClient.client
            self.database_name = database_name
            self.database = self.client[self.database_name]

            print(f"📌 Using database: {self.database_name}")

        except Exception as e:
            raise CustomerException(e, sys)

    def get_collection(self, collection_name: str):
        """Return a collection instance."""
        try:
            return self.database[collection_name]
        except Exception as e:
            raise CustomerException(e, sys)
