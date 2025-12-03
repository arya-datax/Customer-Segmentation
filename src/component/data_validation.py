
#--------------------------------------------- NEW CODE-----------------------------------------------------------------------------------#
import sys
import pandas as pd
from pandas import DataFrame
from scipy.stats import ks_2samp


from src.component import data_injection
from src.entity.artifact_entity import DataInjectionArtifact, DataValidationArtifact
from src.entity.config_entity import DataValidationConfig
from src.exception import CustomerException
from src.logger import logging
from src.utils.main_utils import MainUtils, write_yaml_file


class DataValidation:
    def __init__(self, data_injection_artifact: DataInjectionArtifact, data_validation_config: DataValidationConfig):
        self.data_injection_artifact = data_injection_artifact
        self.data_validation_config = data_validation_config

        self.utils = MainUtils()
        self._schema_config = self.utils.read_schema_config_file()


    def validate_schema_columns(self, dataframe: DataFrame) -> bool:
        """Check if number of columns matches schema."""
        try:
            expected_cols = self._schema_config["columns"]
            status = len(dataframe.columns) == len(expected_cols)

            logging.info(f"Schema column validation result: {status}")
            return status

        except Exception as e:
            raise CustomerException(e, sys) from e

    def validate_split_dataset_schema_columns(self, train_set, test_set):
        """Validate both train & test schema."""
        try:
            logging.info("Validating schema for train & test sets")

            train_status = self.validate_schema_columns(train_set)
            test_status = self.validate_schema_columns(test_set)

            return train_status, test_status

        except Exception as e:
            raise CustomerException(e, sys) from e

    def detect_dataset_drift(self, reference_df: DataFrame, current_df: DataFrame) -> bool:

        try:
            drift_report = {}
            drift_detected = False

            numeric_cols = reference_df.select_dtypes(include=['int64', 'float64']).columns

            for col in numeric_cols:
                ref_col = reference_df[col].dropna()
                cur_col = current_df[col].dropna()

                if len(ref_col) == 0 or len(cur_col) == 0:
                    continue

                stat, p_value = ks_2samp(ref_col, cur_col)

                drift_report[col] = {
                    "ks_statistic": float(stat),
                    "p_value": float(p_value),
                    "drift": p_value < 0.05
                }

                if p_value < 0.05:
                    drift_detected = True

                # Save drift report as YAML
            write_yaml_file(
                file_path=self.data_validation_config.drift_report_file_path,
                content={"drift_details": drift_report, "drift_detected": drift_detected}
                )

            logging.info(f"Drift Status: {drift_detected}")
            return drift_detected

        except Exception as e:
            raise CustomerException(e, sys) from e

    @staticmethod
    def read_file(file_path) -> DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise CustomerException(e, sys) from e

    def initiate_data_validation(self) -> DataValidationArtifact:
        logging.info("Entered Data Validation Stage")

        try:
            # 1. Load train & test
            train_df = self.read_file(self.data_injection_artifact.train_file_path)
            test_df = self.read_file(self.data_injection_artifact.test_file_path)

            # 2. Schema validation
            schema_train, schema_test = self.validate_split_dataset_schema_columns(train_df, test_df)

            # 3. Drift detection
            drift = self.detect_dataset_drift(train_df, test_df)

            print("\n===== DEBUG INFO =====")
            print(f"Schema Train OK : {schema_train}")
            print(f"Schema Test OK  : {schema_test}")
            print(f"Drift Detected  : {drift}")
            print("======================\n")


            # 4. Final validation status
            validation_status = schema_train and schema_test and (not drift)

            data_validation_artifact = DataValidationArtifact(
                validation_status=validation_status,
                valid_train_file_path=self.data_injection_artifact.train_file_path,
                valid_test_file_path=self.data_injection_artifact.test_file_path,
                invalid_train_file_path=self.data_validation_config.invalid_train_file_path,
                invalid_test_file_path=self.data_validation_config.invalid_test_file_path,
                drift_report_file_path=self.data_validation_config.drift_report_file_path
            )

            return data_validation_artifact

        except Exception as e:
            raise CustomerException(e, sys) from e

