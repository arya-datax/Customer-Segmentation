# from math import e
# import sys
# from datetime import datetime
# import os
# from unicodedata import numeric
# from h11 import Data
# import numpy as np
# import pandas as pd
# from pandas import DataFrame
# from sklearn import pipeline
# from sklearn.impute import SimpleImputer
# from sklearn.pipeline import Pipeline
# from sklearn.compose import ColumnTransformer
# from sklearn.preprocessing import StandardScaler,PowerTransformer

# from src.entity.config_entity import DataTransformationConfig
# from src.entity.artifact_entity import DataTransformationArtifact, DataInjectionArtifact, DataValidationArtifact
# from src.component.data_injection import DataIngestion
# from src.constant.traning_pipeline import TARGET_COLUMN
# from src.component.data_clustering import CreateCluster
# from src.exception import CustomerException
# from src.logger import logging
# from src.utils.main_utils import MainUtils

# class DataTransformation:
#     # It receives 3 artifacts/config:

#     # data_ingestion_artifact → contains train.csv & test.csv paths

#     # data_validation_artifact → contains validated schema/info

#     # data_transformation_config → contains config for imputation, scaling, etc.
#     def __init__(self,
#                  data_ingestion_artifact:DataInjectionArtifact,
#                  data_validation_artifact:DataValidationArtifact,
#                  data_transformation_config:DataTransformationConfig):
        
#         # Internal objects created:
#         # used to read files, impute missing values, write transformed objects, etc.
#         self.data_ingestion_artifact = data_ingestion_artifact
#         self.data_validation_artifact = data_validation_artifact
#         self.data_tranformation_config = data_transformation_config

#         self.data_ingestion = DataIngestion()

#         self.imputer_config = SimpleImputer()

#         self.utils = MainUtils()
    
#     # 2. Static Method to Read Data
#     @staticmethod
#     def read_data(file_path:str) -> pd.DataFrame:
#         try:
#             return pd.read_csv(file_path)
#         except:
#             raise CustomerException(e,sys)
        
#     # 3. Main Method: get_new_features()

#     # This is the heart of your feature engineering.
#     # It takes the train_set and test_set and creates new features from old ones.

#     def get_new_feature(self,train_set:DataFrame,test_set:DataFrame) -> DataFrame:

#         # Step 1: Prepare empty DataFrames
#         train_set_with_new_feature = pd.DataFrame()
#         test_set_with_new_feature = pd.DataFrame()

#         # Step 2: Combine them into one dict
#         # So we can apply the same transformation in one loop → no code duplication.
#         datasets = {"train_set":train_set,"test_set":test_set}

#         # Step 3: Loop Over train & test
#         for key in datasets:
#             dataset = datasets[key]


#             ##  creating a new field to store the Age of the customer
#             dataset['Age']=2022-dataset['Year_Birth']   

#             ###  recoding the customer's education level to numeric form (0: high-school, 1: diploma, 2: bachelors, 3: masters, and 4: doctorates)
#             dataset["Education"].replace({"Basic":0,"2n Cycle":1, "Graduation":2, "Master":3, "PhD":4}).astype("int")  

#             #  recoding the customer's marital status to numeric form (0: not living with a partner, 1: living with a partner) 
#             dataset['Marital_Status'].replace({"Married":1, "Together":1, "Absurd":0, "Widow":0, "YOLO":0, "Divorced":0, "Single":0,"Alone":0}).astype("int")

#             dataset["Kidhome"]   = dataset["Kidhome"].astype(int)
#             dataset["Teenhome"]  = dataset["Teenhome"].astype(int)
#             #  creating a new field to store the number of children in the household
#             dataset['Children']=dataset['Kidhome']+dataset['Teenhome']

#             #creating Family_Size
#             dataset['Family_Size']=dataset['Marital_Status']+dataset['Children']+1



#             #  creating a new field to store the total spending of the customer
#             dataset['Total_Spending']=dataset["MntWines"]+ dataset["MntFruits"]+ dataset["MntMeatProducts"]+ dataset["MntFishProducts"]+ dataset["MntSweetProducts"]+ dataset["MntGoldProds"]
#             dataset["Total Promo"] =  dataset["AcceptedCmp1"]+ dataset["AcceptedCmp2"]+ dataset["AcceptedCmp3"]+ dataset["AcceptedCmp4"]+ dataset["AcceptedCmp5"]

#             ## The following code works out how long the customer has been with the company and store the total number of promotions the customers responded to
#             dataset['Dt_Customer']=pd.to_datetime(dataset['Dt_Customer'], format="%d-%m-%Y")
#             today=datetime.today()
#             dataset['Days_as_Customer']=(today-dataset['Dt_Customer']).dt.days
#             dataset['Offers_Responded_To']=dataset['AcceptedCmp1']+dataset['AcceptedCmp2']+dataset['AcceptedCmp3']+dataset['AcceptedCmp4']+dataset['AcceptedCmp5']+dataset['Response']
#             dataset["Parental Status"] = np.where(dataset["Children"] > 0, 1, 0)

#             #dropping columns which are already used to create new features
#             columns_to_drop = ['Year_Birth','Kidhome','Teenhome']
#             dataset.drop(columns = columns_to_drop, axis = 1, inplace=True)
#             dataset.rename(columns={"Marital_Status": "Marital Status","MntWines": "Wines","MntFruits":"Fruits",
#                             "MntMeatProducts":"Meat","MntFishProducts":"Fish","MntSweetProducts":"Sweets",
#                             "MntGoldProds":"Gold","NumWebPurchases": "Web","NumCatalogPurchases":"Catalog",
#                             "NumStorePurchases":"Store","NumDealsPurchases":"Discount Purchases"},
#                     inplace = True)

#             dataset = dataset[
#                 ["Age","Education","Marital Status","Parental Status",
#                 "Children","Income","Total_Spending","Days_as_Customer",
#                 "Recency","Wines","Fruits","Meat","Fish","Sweets","Gold",
#                 "Web","Catalog","Store","Discount Purchases","Total Promo",
#                 "NumWebVisitsMonth"]]
            
#             # Save Train/Test Separately
#             if key == "train_set":
#                 train_set_with_new_feature = pd.concat([train_set_with_new_feature,dataset])
#             else:
#                 test_set_with_new_feature = pd.concat([test_set_with_new_feature,dataset])
        
#         logging.info("New Feature is Created")
#         return train_set_with_new_feature,test_set_with_new_feature
    
#     # 4. Transforming Data
#     def transform_data(self,train_set:DataFrame,test_set:DataFrame) -> DataFrame:

#         logging.info("Entering into Data Tranformation method")

#         try:
#             logging.info("Filtering Numric feature and numeric feature withou outlier")

#             numeric_features = [feature for feature in train_set.columns if train_set[feature].dtype != "O"]

#             outlier_features = ["Wines","Fruits","Meat","Fish","Sweets","Gold","Age","Total_Spending"]

#             numeric_features = [x for x in numeric_features if x not in outlier_features]

#             logging.info("Initialized Simple Imputer and Standard Scaler")

#             numeric_pipeline = Pipeline(steps = [("Imputer",SimpleImputer(**self.imputer_config.__dict__)),
#                                                  ("StandardSclaer",StandardScaler())])
            
#             outlier_pipeline = Pipeline(steps = [("Imputer",SimpleImputer(**self.imputer_config.__dict__)),
#                                                  ("transformer",PowerTransformer(standardize=True))])
            
#             preprocessor = ColumnTransformer([
#                 ("numeric_pipeline",numeric_pipeline,numeric_features),
#                 ("outlier_pipeline",outlier_pipeline,outlier_features)
#             ])



#             preprocessed_train_set = preprocessor.fit_transform(train_set)
#             preprocessed_test_set = preprocessor.fit(test_set)


#            # Converting proprocessed data into dataframe as its consist in .npy so taking deafualt column name as orginal datas et contain 
#             columns = train_set.columns
#             preprocessed_train_set = pd.DataFrame(preprocessed_train_set,columns=columns)
#             preprocessed_test_set = pd.DataFrame(preprocessed_test_set,columns=columns)

#             # Creating and calling directory by its name to store preprocessor object
#             preprocessor_obj_dir = os.path.join(self.data_tranformation_config.transformed_object_file_path)
#             os.makedirs(preprocessor_obj_dir,exist_ok=True)
#             self.utils.save_object(self.data_tranformation_config.transformed_object_file_path,preprocessor)

#             logging.info("Saved Preprocessor object")

#             return preprocessed_train_set,preprocessed_test_set

#         except Exception as e:
#             raise CustomerException(e,sys) from e



#     ## 5 . Final Pipeline to initiate DATA TRANSOFRMATION where all above component call in sequential manner
#     def initiate_data_transformation(self):
        
#         try:
        
#             if self.data_validation_artifact.validation_status:
                
#                 # 1. Reading Data from data injection artifact where we store train and test
#                 train_set = DataTransformation.read_data(file_path=self.data_ingestion_artifact.train_file_path)
#                 test_set = DataTransformation.read_data(file_path=self.data_ingestion_artifact.test_file_path)

#                 # 2. Now we have both data using above methood Get New feature using fucntion
#                 train_set, test_set = self.get_new_feature(train_set,test_set)

#                 logging.info("Featuresa are Extracted")

#                 # 3. Now tranform  the both feature
#                 preprocessed_train_set, preprocessed_test_set = self.transform_data(train_set,test_set)

#                 # 4. Aplying pca from here and creating cluster using k means as taget column
#                 cluster_creator = CreateCluster()

#                 # 5. Applying labels to both train and test columns
#                 labelled_train_set = cluster_creator.initalize_clustering(preprocessed_data=preprocessed_train_set)
#                 labelled_test_set = cluster_creator.initalize_clustering(preprocessed_data=preprocessed_test_set)

#                 #6. Splitting data into feature and target also Train/Test:-
#                 x_train = labelled_train_set.drop(columns = ["TARGET_COLUMNS"],axis=1)
#                 y_train = labelled_train_set["TARGET_COLUMNS"]

#                 x_test = labelled_test_set.drop(columns = ["TARGET_COLUMNS"], axis=1)
#                 y_test = labelled_test_set["TARGET_COLUMNS"]

#                 # 7 Concatenate both numpy as a both in column form feature and target collumns
#                 train_arr = np.c_[np.array(x_train),np.array(y_train)]
#                 test_arr = np.c_[np.array(x_test),np.array(y_test)]

#                 #8. save both numpy array file using method store in utils
#                 self.utils.save_numpy_array_data(self.data_tranformation_config.transformed_train_file_path,array = train_arr)
#                 self.utils.save_numpy_array_data(self.data_tranformation_config.transformed_test_file_path,array=test_arr)

#                 data_transformation_artifact = DataTransformationArtifact(
#                     transformed_object_file_path=self.data_tranformation_config.transformed_object_file_path,
#                     transformed_train_file_path=self.data_tranformation_config.transformed_train_file_path,
#                     transformed_test_file_path=self.data_tranformation_config.transformed_test_file_path
#                 )

#                 return data_transformation_artifact
#             else:
#                 raise Exception("Data Validation Fail....")
#         except Exception as e:
#             raise CustomerException(e,sys) from e


# -------------------------------------------------------NEW CODE---------------------------------------------------------------------------------
from math import e
import sys
from datetime import datetime
import os
import numpy as np
import pandas as pd
from pandas import DataFrame
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, PowerTransformer
from sklearn.impute import SimpleImputer

from src.entity.config_entity import DataTransformationConfig
from src.entity.artifact_entity import DataTransformationArtifact, DataInjectionArtifact, DataValidationArtifact
from src.component.data_injection import DataIngestion
from src.constant.traning_pipeline import TARGET_COLUMN
from src.component.data_clustering import CreateCluster
from src.exception import CustomerException
from src.logger import logging
from src.utils.main_utils import MainUtils

pd.set_option('future.no_silent_downcasting', True)



class DataTransformation:

    def __init__(self,
                 data_ingestion_artifact: DataInjectionArtifact,
                 data_validation_artifact: DataValidationArtifact,
                 data_transformation_config: DataTransformationConfig):

        self.data_ingestion_artifact = data_ingestion_artifact
        self.data_validation_artifact = data_validation_artifact
        self.data_tranformation_config = data_transformation_config

        self.data_ingestion = DataIngestion()
        self.imputer_config = SimpleImputer()
        self.utils = MainUtils()

    @staticmethod
    def read_data(file_path: str) -> pd.DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise CustomerException(e, sys)

    def get_new_feature(self, train_set: DataFrame, test_set: DataFrame) -> DataFrame:

        train_set_with_new_feature = pd.DataFrame()
        test_set_with_new_feature = pd.DataFrame()

        datasets = {"train_set": train_set, "test_set": test_set}

        for key in datasets:
            dataset = datasets[key]

            # Age
            dataset['Age'] = 2022 - dataset['Year_Birth']

            # Education numeric mapping
            dataset["Education"] = dataset["Education"].replace({
                "Basic": 0,
                "2n Cycle": 1,
                "Graduation": 2,
                "Master": 3,
                "PhD": 4
            }).astype(int)

            # Marital Status numeric mapping
            dataset['Marital_Status'] = dataset['Marital_Status'].replace({
                "Married": 1, "Together": 1, "Absurd": 0, "Widow": 0, "YOLO": 0,
                "Divorced": 0, "Single": 0, "Alone": 0
            }).astype(int)

            # Kidhome & Teenhome to int
            dataset["Kidhome"] = dataset["Kidhome"].astype(int)
            dataset["Teenhome"] = dataset["Teenhome"].astype(int)

            # Children & Family_Size
            dataset['Children'] = dataset['Kidhome'] + dataset['Teenhome']
            dataset['Family_Size'] = dataset['Marital_Status'] + dataset['Children'] + 1

            # Total Spending
            dataset['Total_Spending'] = dataset["MntWines"] + dataset["MntFruits"] + \
                                        dataset["MntMeatProducts"] + dataset["MntFishProducts"] + \
                                        dataset["MntSweetProducts"] + dataset["MntGoldProds"]

            dataset["Total Promo"] = dataset["AcceptedCmp1"] + dataset["AcceptedCmp2"] + \
                                     dataset["AcceptedCmp3"] + dataset["AcceptedCmp4"] + dataset["AcceptedCmp5"]

            # Days as customer
            dataset['Dt_Customer'] = pd.to_datetime(dataset['Dt_Customer'], format="%d-%m-%Y")
            today = datetime.today()
            dataset['Days_as_Customer'] = (today - dataset['Dt_Customer']).dt.days

            # Offers responded & Parental Status
            dataset['Offers_Responded_To'] = dataset["AcceptedCmp1"] + dataset["AcceptedCmp2"] + \
                                             dataset["AcceptedCmp3"] + dataset["AcceptedCmp4"] + \
                                             dataset["AcceptedCmp5"] + dataset["Response"]

            dataset["Parental Status"] = np.where(dataset["Children"] > 0, 1, 0)

            # Drop old columns
            columns_to_drop = ['Year_Birth', 'Kidhome', 'Teenhome']
            dataset.drop(columns=columns_to_drop, axis=1, inplace=True)

            # Rename columns
            dataset.rename(columns={
                "Marital_Status": "Marital Status",
                "MntWines": "Wines",
                "MntFruits": "Fruits",
                "MntMeatProducts": "Meat",
                "MntFishProducts": "Fish",
                "MntSweetProducts": "Sweets",
                "MntGoldProds": "Gold",
                "NumWebPurchases": "Web",
                "NumCatalogPurchases": "Catalog",
                "NumStorePurchases": "Store",
                "NumDealsPurchases": "Discount Purchases"
            }, inplace=True)

            dataset = dataset[[
                "Age", "Education", "Marital Status", "Parental Status",
                "Children", "Income", "Total_Spending", "Days_as_Customer",
                "Recency", "Wines", "Fruits", "Meat", "Fish", "Sweets", "Gold",
                "Web", "Catalog", "Store", "Discount Purchases", "Total Promo",
                "NumWebVisitsMonth"
            ]]

            if key == "train_set":
                train_set_with_new_feature = pd.concat([train_set_with_new_feature, dataset])
            else:
                test_set_with_new_feature = pd.concat([test_set_with_new_feature, dataset])

        logging.info("New Features Created")
        return train_set_with_new_feature, test_set_with_new_feature

    def transform_data(self, train_set: DataFrame, test_set: DataFrame) -> DataFrame:
        logging.info("Entering Data Transformation method")
        try:
            numeric_features = [f for f in train_set.columns if train_set[f].dtype != "O"]
            outlier_features = ["Wines", "Fruits", "Meat", "Fish", "Sweets", "Gold", "Age", "Total_Spending"]
            numeric_features = [x for x in numeric_features if x not in outlier_features]

            numeric_pipeline = Pipeline(steps=[
                ("Imputer", SimpleImputer(**self.imputer_config.__dict__)),
                ("StandardScaler", StandardScaler())
            ])

            outlier_pipeline = Pipeline(steps=[
                ("Imputer", SimpleImputer(**self.imputer_config.__dict__)),
                ("PowerTransformer", PowerTransformer(standardize=True))
            ])

            preprocessor = ColumnTransformer([
                ("numeric_pipeline", numeric_pipeline, numeric_features),
                ("outlier_pipeline", outlier_pipeline, outlier_features)
            ])

            preprocessed_train_set = preprocessor.fit_transform(train_set)
            preprocessed_test_set = preprocessor.transform(test_set)

            columns = train_set.columns
            preprocessed_train_set = pd.DataFrame(preprocessed_train_set, columns=columns)
            preprocessed_test_set = pd.DataFrame(preprocessed_test_set, columns=columns)

            os.makedirs(os.path.dirname(self.data_tranformation_config.transformed_object_file_path), exist_ok=True)
            self.utils.save_object(self.data_tranformation_config.transformed_object_file_path, preprocessor)

            logging.info("Saved Preprocessor object")
            return preprocessed_train_set, preprocessed_test_set

        except Exception as e:
            raise CustomerException(e, sys) from e

    def initiate_data_transformation(self):
        try:
            if self.data_validation_artifact.validation_status:
                train_set = DataTransformation.read_data(self.data_ingestion_artifact.train_file_path)
                test_set = DataTransformation.read_data(self.data_ingestion_artifact.test_file_path)

                train_set, test_set = self.get_new_feature(train_set, test_set)
                logging.info("Features extracted")

                preprocessed_train_set, preprocessed_test_set = self.transform_data(train_set, test_set)

                cluster_creator = CreateCluster()
                labelled_train_set = cluster_creator.initalize_clustering(preprocessed_train_set)
                labelled_test_set = cluster_creator.initalize_clustering(preprocessed_test_set)

                x_train = labelled_train_set.drop(columns=[TARGET_COLUMN], axis=1)
                y_train = labelled_train_set[TARGET_COLUMN]
                x_test = labelled_test_set.drop(columns=[TARGET_COLUMN], axis=1)
                y_test = labelled_test_set[TARGET_COLUMN]

                train_arr = np.c_[x_train.to_numpy(), y_train.to_numpy()]
                test_arr = np.c_[x_test.to_numpy(), y_test.to_numpy()]

                self.utils.save_numpy_array_data(self.data_tranformation_config.transformed_train_file_path, train_arr)
                self.utils.save_numpy_array_data(self.data_tranformation_config.transformed_test_file_path, test_arr)

                return DataTransformationArtifact(
                    transformed_object_file_path=self.data_tranformation_config.transformed_object_file_path,
                    transformed_train_file_path=self.data_tranformation_config.transformed_train_file_path,
                    transformed_test_file_path=self.data_tranformation_config.transformed_test_file_path
                )
            else:
                raise Exception("Data Validation Failed")
        except Exception as e:
            raise CustomerException(e, sys) from e
