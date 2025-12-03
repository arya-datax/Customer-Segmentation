from sqlite3 import DatabaseError
import sys
from pandas import DataFrame

from regex import R
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

from src.constant.traning_pipeline import TARGET_COLUMN
from src.entity.config_entity import PCAConfig
from src.exception import CustomerException
from src.logger import logging

# class CreateCluster:
#     def __init__(self):
#         self.pca_config = PCAConfig()

#     # This Method implent pca on data set and crate component 2 :- PC1, PC2
#     def get_dataset_using_pca(self,preprocessed_data:DataFrame):

#         try:
#             pca_object = PCA(**self.pca_config.__dict__).fit(preprocessed_data)
            
#             reduced_data = pca_object.fit_transform(preprocessed_data)

#             logging.info("PCA Transformation is done")

#             return reduced_data
#         except Exception as e:
#             raise CustomerException(e,sys) from e

#     def initalize_clustering(self,preprocessed_data:DataFrame):

#         try:
#             logging.info("Initalize Clustering...")

#             reduced_data = self.get_dataset_using_pca(preprocessed_data)
            
#             model = KMeans(n_clusters=3).fit(reduced_data)

#             preprocessed_data["TARGET_COLUMN"] = model.labels_.astype(int)

#             logging.info("Clustering Done")

#             return preprocessed_data
#         except Exception as e:
#             raise CustomerException(e,sys) from e

class CreateCluster:
    def __init__(self):
        self.pca_config = PCAConfig()

    def get_dataset_using_pca(self, preprocessed_data: DataFrame):
        try:
            pca_object = PCA(**self.pca_config.__dict__)
            reduced_data = pca_object.fit_transform(preprocessed_data)
            logging.info("PCA Transformation is done")
            return reduced_data
        except Exception as e:
            raise CustomerException(e, sys) from e

    def initalize_clustering(self, preprocessed_data: DataFrame):
        try:
            logging.info("Initializing Clustering...")

            reduced_data = self.get_dataset_using_pca(preprocessed_data)
            
            model = KMeans(n_clusters=3).fit(reduced_data)

            # Use the constant column name, not string
            preprocessed_data[TARGET_COLUMN] = model.labels_.astype(int)

            logging.info("Clustering Done")

            return preprocessed_data
        except Exception as e:
            raise CustomerException(e, sys) from e
