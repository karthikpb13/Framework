
import pandas as pd

from utils.test_data_reader import get_test_queries


queries = get_test_queries()


# Record Count Validation Functions


def source_count(source_engine):

    query = queries["record_count"]["source_count"]

    df = pd.read_sql(
        query,
        source_engine
    )

    return df.iloc[0, 0]



def target_count(target_engine):

    query = queries["record_count"]["target_count"]

    df = pd.read_sql(
        query,
        target_engine
    )

    return df.iloc[0, 0]


# Duplicate Validation Functions

def source_duplicates(source_engine):

    query = queries["duplicate_check"]["source_duplicates"]

    df = pd.read_sql(
        query,
        source_engine
    )

    return df


def target_duplicates(target_engine):

    query = queries["duplicate_check"]["target_duplicates"]

    df = pd.read_sql(
        query,
        target_engine
    )

    return df


# Generic Source vs Target Column Validation

def compare_column_data(
    source_engine,
    target_engine,
    source_query,
    target_query,
    key_column,
    source_column,
    target_column
):

    source_df = pd.read_sql(
        source_query,
        source_engine
    )

    target_df = pd.read_sql(
        target_query,
        target_engine
    )

    # Merge source and target using common key
    comparison_df = pd.merge(
        source_df,
        target_df,
        on=key_column,
        how="outer",
        suffixes=("_source", "_target"),
        indicator=True
    )

    # Identify mismatched records
    failed_records = comparison_df[
        (comparison_df["_merge"] != "both") |
        (
            comparison_df[f"{source_column}_source"].fillna("<NULL>") !=
            comparison_df[f"{target_column}_target"].fillna("<NULL>")
        )
    ]

    failed_records = failed_records[
        [
            key_column,
            f"{source_column}_source",
            f"{target_column}_target"
        ]
    ]

    status = "PASS" if len(failed_records) == 0 else "FAIL"

    result = (
        "Source and Target data matched"
        if status == "PASS"
        else failed_records.to_dict(orient="records")
    )

    return result, status, failed_records
