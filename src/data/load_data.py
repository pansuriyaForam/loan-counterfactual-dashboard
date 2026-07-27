import logging
from pathlib import Path

import pandas as pd
import yaml


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

CONFIG_PATH = Path("config.yaml")


def load_config(config_path=CONFIG_PATH):
    """
    Load project configuration.
    """

    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)

        logger.info("Config loaded successfully.")

        return config

    except Exception as e:
        logger.error(
            f"Unable to load config file: {e}"
        )
        raise


def load_excel(path):
    """
    Load an Excel file and return a DataFrame.
    """

    try:
        df = pd.read_excel(path)

        logger.info(
            f"Loaded {path}"
        )

        logger.info(
            f"Shape: {df.shape}"
        )

        return df

    except FileNotFoundError:
        logger.error(
            f"File not found: {path}"
        )
        raise

    except Exception as e:
        logger.error(
            f"Unexpected error while loading {path}: {e}"
        )
        raise


def validate_duplicates(df, column_name):
    """
    Validate uniqueness of a key column.
    """

    if not df[column_name].is_unique:
        raise ValueError(
            f"Duplicate values found in {column_name}."
        )

    logger.info(
        f"No duplicate values found in '{column_name}'."
    )


def validate_target(df, target):
    """
    Validate target column existence.
    """

    if target not in df.columns:
        raise ValueError(
            f"Target column '{target}' not found."
        )

    logger.info(
        f"Target column '{target}' found."
    )


def merge_datasets(
    internal_df,
    external_df
):
    """
    Merge datasets using PROSPECTID.
    """

    merged_df = internal_df.merge(
        external_df,
        on="PROSPECTID",
        how="inner"
    )

    logger.info(
        f"Merged Shape: {merged_df.shape}"
    )

    return merged_df


def log_target_distribution(
    df,
    target
):
    """
    Log target distribution.
    """

    logger.info(
        "\nTarget Distribution:\n"
        f"{df[target].value_counts()}"
    )


def main():

    config = load_config()

    internal_df = load_excel(
        config["data"]["internal_data"]
    )

    external_df = load_excel(
        config["data"]["external_data"]
    )

    validate_duplicates(
        internal_df,
        "PROSPECTID"
    )

    validate_duplicates(
        external_df,
        "PROSPECTID"
    )

    merged_df = merge_datasets(
        internal_df,
        external_df
    )

    target = config["target_column"]

    validate_target(
        merged_df,
        target
    )

    log_target_distribution(
        merged_df,
        target
    )

    logger.info(
        "Data loading completed successfully."
    )

    return merged_df


if __name__ == "__main__":
    main()