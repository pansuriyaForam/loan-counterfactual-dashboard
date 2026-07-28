import logging
from pathlib import Path

import pandas as pd
from pandas._typing import MergeHow
import yaml


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config.yaml"


def load_config(config_path: Path = CONFIG_PATH) -> dict:
    """
    Load project configuration from YAML file.
    """
    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)
        logger.info("Configuration loaded successfully from %s", config_path)
        return config
    except FileNotFoundError:
        logger.error("Config file not found: %s", config_path)
        raise
    except Exception as e:
        logger.error("Failed to load config: %s", e)
        raise


def resolve_path(path_str: str) -> Path:
    """
    Resolve a path string from config relative to project root.
    If already absolute, return as-is.
    """
    path = Path(path_str)
    if path.is_absolute():
        return path
    return (PROJECT_ROOT / path).resolve()


def load_excel(path_str: str) -> pd.DataFrame:
    """
    Load an Excel file and return a DataFrame.
    Raises FileNotFoundError if path doesn't exist.
    Raises ValueError if resulting DataFrame is empty.
    """
    resolved_path = resolve_path(path_str)

    if not resolved_path.exists():
        logger.error("File not found: %s", resolved_path)
        raise FileNotFoundError(f"File not found: {resolved_path}")

    try:
        df = pd.read_excel(resolved_path)
    except Exception as e:
        logger.error("Error reading Excel file %s: %s", resolved_path, e)
        raise

    if df.empty:
        logger.error("Loaded DataFrame is empty: %s", resolved_path)
        raise ValueError(f"Empty DataFrame from {resolved_path}")

    logger.info("Loaded %s — Shape: %s", resolved_path.name, df.shape)
    return df


def validate_column_exists(df: pd.DataFrame, column_name: str, dataset_label: str = "") -> None:
    """
    Check that a required column exists in the DataFrame.
    Raises ValueError with a descriptive message if missing.
    """
    if column_name not in df.columns:
        msg = f"Column '{column_name}' not found"
        if dataset_label:
            msg += f" in {dataset_label}"
        logger.error(msg)
        raise ValueError(msg)


def validate_duplicates(df: pd.DataFrame, column_name: str, dataset_label: str = "") -> None:
    """
    Validate that a key column has no duplicate values.
    """
    validate_column_exists(df, column_name, dataset_label)

    if not df[column_name].is_unique:
        msg = f"Duplicate values found in column '{column_name}'"
        if dataset_label:
            msg += f" in {dataset_label}"
        logger.error(msg)
        raise ValueError(msg)

    logger.info("No duplicates in '%s'%s.", column_name, f" ({dataset_label})" if dataset_label else "")


def merge_datasets(
    internal_df: pd.DataFrame,
    external_df: pd.DataFrame,
    merge_key: str,
    how: MergeHow = "inner"
) -> pd.DataFrame:
    """
    Merge internal and external datasets on a common key column.
    Logs merge statistics including row counts before and after.
    """
    logger.info("Merging datasets on '%s' (how='%s')...", merge_key, how)
    logger.info("Internal shape: %s | External shape: %s", internal_df.shape, external_df.shape)

    merged_df = internal_df.merge(external_df, on=merge_key, how=how)

    # Warn about data loss
    rows_lost = max(len(internal_df), len(external_df)) - len(merged_df)
    if rows_lost > 0:
        logger.warning(
            "Merge resulted in %d fewer rows than the larger input DataFrame. "
            "Check for mismatched keys or non-overlapping '%s' values.",
            rows_lost, merge_key
        )

    logger.info("Merged shape: %s", merged_df.shape)
    return merged_df


def log_target_distribution(df: pd.DataFrame, target: str) -> None:
    """
    Log the distribution of the target column.
    """
    dist = df[target].value_counts()
    logger.info("Target column '%s' distribution:", target)
    for value, count in dist.items():
        logger.info("  %s: %d (%.1f%%)", value, count, 100 * count / len(df))


def main() -> pd.DataFrame:
    """
    Main execution: load config, read datasets, validate, merge, inspect.
    Returns the merged DataFrame.
    """
    config = load_config()

    # Extract settings from config
    internal_path = config["data"]["internal_data"]
    external_path = config["data"]["external_data"]
    merge_key = config.get("merge_key", "PROSPECTID")  # fallback if key missing in config
    target = config["target_column"]

    logger.info("=== Starting data loading pipeline ===")

    # Load raw data
    internal_df = load_excel(internal_path)
    external_df = load_excel(external_path)

    # Validate merge key uniqueness in both datasets
    validate_duplicates(internal_df, merge_key, dataset_label="internal")
    validate_duplicates(external_df, merge_key, dataset_label="external")

    # Merge
    merged_df = merge_datasets(internal_df, external_df, merge_key=merge_key)

    # Validate target column exists after merge
    validate_column_exists(merged_df, target, dataset_label="merged dataset")

    # Log target distribution
    log_target_distribution(merged_df, target)

    logger.info("=== Data loading completed successfully ===")
    return merged_df


if __name__ == "__main__":
    main()