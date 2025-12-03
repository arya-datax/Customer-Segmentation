# from src.data_access.customer_data import Customerdata
# from src.constant.database import database_name,collection_name

# import sys
# import pandas as pd
# from src.exception import CustomerException

# customer_data = Customerdata()
# df = customer_data.export_collection_as_dataframe(collection_name=collection_name, database_name=database_name)
# print(df.head())



# from dotenv import load_dotenv
# import os

# load_dotenv()  # this loads variables from .env into environment

# mongo_db_url = os.getenv("MONGODB_URL")
# print("MongoDB URL:", mongo_db_url)




# Testing connection and printing data

# import sys

# from src.data_access.customer_data import CustomerData
# from src.constant.database import database_name, collection_name
# from src.exception import CustomerException

# def test_mongo_connection():
#     try:
#         print("\n🔍 Testing MongoDB connection...")

#         # Create CustomerData object (initializes MongoDBClient)
#         customer = CustomerData()

#         print("✅ CustomerData initialized successfully.")
#         print(f"📁 Database: {database_name}")
#         print(f"📂 Collection: {collection_name}")

#         # Fetch data
#         df = customer.export_collection_as_dataframe(
#             collection_name=collection_name,
#             database_name=database_name
#         )

#         print("\n📊 DataFrame Loaded Successfully!")
#         print(df.head())          # Show first 5 rows
#         print(f"\n📌 Total Rows: {len(df)}")

#         print("\n🎉 Test Passed. MongoDB connection working fine!")

#     except CustomerException as e:
#         print("\n❌ TEST FAILED — CustomerException")
#         print(str(e))

#     except Exception as e:
#         print("\n❌ TEST FAILED — Unexpected Error")
#         print(str(e))

# if __name__ == "__main__":
#     test_mongo_connection()

# import sys
# from src.component.data_injection import DataIngestion
# from src.entity.config_entity import DataInjectionConfig
# from src.exception import CustomerException

# if __name__ == "__main__":
#     try:
#         print("Testing Data Ingestion...")
#         config = DataInjectionConfig()
#         ingection = DataIngestion(config)
#         artifact = ingection.initiate_data_ingestion()

#         print("\n==== Data Ingestion Completed Successfully ====")
#         print(f"Training File Path: {artifact.train_file_path}")
#         print(f"Testing File Path: {artifact.test_file_path}")

#     except CustomerException as ce:
#         print("CustomerException:", ce)
#     except Exception as e:
#         print("Unexpected Error:", e)

# import sys
# from src.component.data_injection import DataIngestion
# from src.component.data_validation import DataValidation
# from src.entity.config_entity import DataInjectionConfig, DataValidationConfig
# from src.exception import CustomerException


# if __name__ == "__main__":
#     try:
#         print("\n==================== TESTING DATA VALIDATION ====================")

#         # ======================= 1. RUN DATA INGESTION =========================
#         print("\n🔹 Running Data Ingestion...")
#         ingestion_config = DataInjectionConfig()
#         ingestion = DataIngestion(ingestion_config)
#         ingestion_artifact = ingestion.initiate_data_ingestion()

#         print("\n✅ Data Ingestion Completed Successfully")
#         print(f"📌 Train file: {ingestion_artifact.train_file_path}")
#         print(f"📌 Test file : {ingestion_artifact.test_file_path}")

#         # ======================= 2. DATA VALIDATION CONFIG =====================
#         print("\n🔹 Preparing Data Validation Config...")
#         validation_config = DataValidationConfig()

#         # ======================= 3. INITIALIZE DATA VALIDATION =================
#         print("\n🔹 Running Data Validation...")
#         validator = DataValidation(
#             data_injection_artifact=ingestion_artifact,
#             data_validation_config=validation_config
#         )

#         # ======================= 4. RUN THE VALIDATION ========================
#         validation_artifact = validator.initiate_data_validation()

#         print("\n==================== DATA VALIDATION COMPLETED ====================")

#         print(f"\n📌 Validation Status          : {validation_artifact.validation_status}")
#         print(f"📌 Valid Train File Path      : {validation_artifact.valid_train_file_path}")
#         print(f"📌 Valid Test File Path       : {validation_artifact.valid_test_file_path}")
#         print(f"📌 Invalid Train File Path    : {validation_artifact.invalid_train_file_path}")
#         print(f"📌 Invalid Test File Path     : {validation_artifact.invalid_test_file_path}")
#         print(f"📌 Drift Report Saved At      : {validation_artifact.drift_report_file_path}")

#         if validation_artifact.validation_status:
#             print("\n🎉 DATA VALIDATION PASSED! Everything looks good.")
#         else:
#             print("\n⚠️ DATA VALIDATION FAILED! Check drift report and schema issues.")

#     except CustomerException as ce:
#         print("\n❌ CustomerException Occurred:")
#         print(ce)

#     except Exception as e:
#         print("\n❌ Unexpected Error:")
#         print(e)




import sys
from src.component.data_injection import DataIngestion
from src.component.data_validation import DataValidation
from src.component.data_transformation import DataTransformation

from src.entity.config_entity import (
    DataInjectionConfig,
    DataValidationConfig,
    DataTransformationConfig
)

from src.exception import CustomerException


if __name__ == "__main__":
    try:
        print("\n==================== TESTING FULL DATA PIPELINE ====================")

        # ======================================================================
        # 1. RUN DATA INGESTION
        # ======================================================================
        print("\n🔹 Running Data Ingestion...")
        ingestion_config = DataInjectionConfig()
        ingestion = DataIngestion(ingestion_config)
        ingestion_artifact = ingestion.initiate_data_ingestion()

        print("\n✅ Data Ingestion Completed Successfully")
        print(f"📌 Train file: {ingestion_artifact.train_file_path}")
        print(f"📌 Test file : {ingestion_artifact.test_file_path}")

        # ======================================================================
        # 2. RUN DATA VALIDATION
        # ======================================================================
        print("\n🔹 Preparing Data Validation Config...")
        validation_config = DataValidationConfig()

        print("\n🔹 Running Data Validation...")
        validator = DataValidation(
            data_injection_artifact=ingestion_artifact,
            data_validation_config=validation_config
        )
        validation_artifact = validator.initiate_data_validation()

        print("\n==================== DATA VALIDATION COMPLETED ====================")
        print(f"📌 Validation Status       : {validation_artifact.validation_status}")
        print(f"📌 Valid Train File Path   : {validation_artifact.valid_train_file_path}")
        print(f"📌 Valid Test File Path    : {validation_artifact.valid_test_file_path}")
        print(f"📌 Invalid Train File Path : {validation_artifact.invalid_train_file_path}")
        print(f"📌 Invalid Test File Path  : {validation_artifact.invalid_test_file_path}")
        print(f"📌 Drift Report File Path  : {validation_artifact.drift_report_file_path}")

        if validation_artifact.validation_status:
            print("\n🎉 DATA VALIDATION PASSED!")
        else:
            print("\n⚠️ DATA VALIDATION FAILED!")
            sys.exit(1)

        # ======================================================================
        # 3. RUN DATA TRANSFORMATION
        # ======================================================================
        print("\n🔹 Preparing Data Transformation Config...")
        transformation_config = DataTransformationConfig()

        print("\n🔹 Running Data Transformation...")

        transformer = DataTransformation(
            data_ingestion_artifact=ingestion_artifact,
            data_validation_artifact=validation_artifact,
            data_transformation_config=transformation_config,
        )

        transformation_artifact = transformer.initiate_data_transformation()

        print("\n==================== DATA TRANSFORMATION COMPLETED ====================")
        print(f"📌 Transformed Train Array File : {transformation_artifact.transformed_train_file_path}")
        print(f"📌 Transformed Test Array File  : {transformation_artifact.transformed_test_file_path}")
        print(f"📌 Preprocessor Object Path     : {transformation_artifact.transformed_object_file_path}")

        print("\n🎉 FULL PIPELINE SUCCESSFULLY COMPLETED!")

    except CustomerException as ce:
        print("\n❌ CustomerException Occurred:")
        print(ce)

    except Exception as e:
        print("\n❌ Unexpected Error:")
        print(e)

