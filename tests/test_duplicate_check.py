
from logging import info

import pytest

from conftest import target_engine
from utils.validation import target_duplicates
from utils.logger import get_logger
from utils.excel_report import generate_excel_report
from utils.query_metadata import extract_table_metadata
from utils.test_data_reader import get_test_queries

logger = get_logger(
    "duplicate_check",
    "logs/duplicate_check.log"
)

queries = get_test_queries()

target_query_supplier_silver = queries["duplicate_check"]["target_duplicates_silve_supplier"]


@pytest.mark.duplicates
def test_duplicate_validation_supplier(target_engine):

    logger.info("Starting target duplicate validation")

    try:
        target = extract_table_metadata(target_query_supplier_silver)
        
        logger.info(
                    "Target Table: %s.%s.%s",
                    target["catalog"],
                    target["schema"],
                    target["table"]
        )

        target_duplicates_df = target_duplicates(target_engine, target_query_supplier_silver)
        target_duplicate_count = len(target_duplicates_df)

        status = "PASS" if target_duplicate_count == 0 else "FAIL"

        result = {
            "target_table": f"{target['catalog']}.{target['schema']}.{target['table']}",
            "duplicate_count": target_duplicate_count,
            "status": status
        }   

        generate_excel_report(
            validation_type="Duplicate Check",
            source_query="No source query for duplicate check",
            target_query=target_query_supplier_silver,
            result=result,
            status=status
        )

        logger.info(
            "Validation status: %s, Duplicate Count: %d",status, target_duplicate_count
        )
        logger.info(
            "Excel report generated for duplicate validation"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Target duplicate validation PASSED")

    except Exception as e:
        logger.exception("Target duplicate validation failed: %s", e)
        raise


target_query_inventory_silver = queries["duplicate_check"]["target_duplicates_silver_inventory"]

@pytest.mark.duplicates
def test_duplicate_validation_inventory(target_engine):

    logger.info("Starting target duplicate validation for inventory")

    try:
        target_query_inventory_silver = queries["duplicate_check"]["target_duplicates_silver_inventory"]
        target = extract_table_metadata(target_query_inventory_silver)
        
        logger.info(
                    "Target Table: %s.%s.%s",
                    target["catalog"],
                    target["schema"],
                    target["table"]
        )

        target_duplicates_df = target_duplicates(target_engine, target_query_inventory_silver)
        target_duplicate_count = len(target_duplicates_df)

        status = "PASS" if target_duplicate_count == 0 else "FAIL"

        result = {
            "target_table": f"{target['catalog']}.{target['schema']}.{target['table']}",
            "duplicate_count": target_duplicate_count,
            "status": status
        }   

        generate_excel_report(
            validation_type="Duplicate Check",
            source_query="No source query for duplicate check",
            target_query=target_query_inventory_silver,
            result=result,
            status=status
        )

        logger.info(
            "Validation status: %s, Duplicate Count: %d",status, target_duplicate_count
        )
        logger.info(
            "Excel report generated for duplicate validation"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Target duplicate validation PASSED")

    except Exception as e:
        logger.exception("Target duplicate validation failed: %s", e)
        raise


target_query_sales_silver = queries["duplicate_check"]["target_duplicates_silver_sales"]

@pytest.mark.duplicates
def test_duplicate_validation_sales(target_engine):
    logger.info("Starting target duplicate validation for sales")

    try:
        target_query_sales_silver = queries["duplicate_check"]["target_duplicates_silver_sales"]
        target = extract_table_metadata(target_query_sales_silver)
        
        logger.info(
                    "Target Table: %s.%s.%s",
                    target["catalog"],
                    target["schema"],
                    target["table"]
        )

        target_duplicates_df = target_duplicates(target_engine, target_query_sales_silver)
        target_duplicate_count = len(target_duplicates_df)

        status = "PASS" if target_duplicate_count == 0 else "FAIL"

        result = {
            "target_table": f"{target['catalog']}.{target['schema']}.{target['table']}",
            "duplicate_count": target_duplicate_count,
            "status": status
        }   

        generate_excel_report(
            validation_type="Duplicate Check",
            source_query="No source query for duplicate check",
            target_query=target_query_sales_silver,
            result=result,
            status=status
        )

        logger.info(
            "Validation status: %s, Duplicate Count: %d",status, target_duplicate_count
        )
        logger.info(
            "Excel report generated for duplicate validation"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Target duplicate validation PASSED")

    except Exception as e:
        logger.exception("Target duplicate validation failed: %s", e)
        raise   


target_query_store_silver = queries["duplicate_check"]["target_duplicates_silver_store"]

@pytest.mark.duplicates
def test_duplicate_validation_store(target_engine):
    logger.info("Starting target duplicate validation for store")

    try:
        target_query_store_silver = queries["duplicate_check"]["target_duplicates_silver_store"]
        target = extract_table_metadata(target_query_store_silver)
        
        logger.info(
                    "Target Table: %s.%s.%s",
                    target["catalog"],
                    target["schema"],
                    target["table"]
        )

        target_duplicates_df = target_duplicates(target_engine, target_query_store_silver)
        target_duplicate_count = len(target_duplicates_df)

        status = "PASS" if target_duplicate_count == 0 else "FAIL"

        result = {
            "target_table": f"{target['catalog']}.{target['schema']}.{target['table']}",
            "duplicate_count": target_duplicate_count,
            "status": status
        }   

        generate_excel_report(
            validation_type="Duplicate Check",
            source_query="No source query for duplicate check",
            target_query=target_query_store_silver,
            result=result,
            status=status
        )

        logger.info(
            "Validation status: %s, Duplicate Count: %d",status, target_duplicate_count
        )
        logger.info(
            "Excel report generated for duplicate validation"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Target duplicate validation PASSED")

    except Exception as e:
        logger.exception("Target duplicate validation failed: %s", e)
        raise   

target_query_product_silver = queries["duplicate_check"]["target_duplicates_silver_product"]

@pytest.mark.duplicates
def test_duplicate_validation_product(target_engine):   
    
    logger.info("Starting target duplicate validation for product")

    try:
        target_query_product_silver = queries["duplicate_check"]["target_duplicates_silver_product"]
        target = extract_table_metadata(target_query_product_silver)
        
        logger.info(
                    "Target Table: %s.%s.%s",
                    target["catalog"],
                    target["schema"],
                    target["table"]
        )

        target_duplicates_df = target_duplicates(target_engine, target_query_product_silver)
        target_duplicate_count = len(target_duplicates_df)

        status = "PASS" if target_duplicate_count == 0 else "FAIL"

        result = {
            "target_table": f"{target['catalog']}.{target['schema']}.{target['table']}",
            "duplicate_count": target_duplicate_count,
            "status": status
        }   

        generate_excel_report(
            validation_type="Duplicate Check",
            source_query="No source query for duplicate check",
            target_query=target_query_product_silver,
            result=result,
            status=status
        )

        logger.info(
            "Validation status: %s, Duplicate Count: %d",status, target_duplicate_count
        )
        logger.info(
            "Excel report generated for duplicate validation"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Target duplicate validation PASSED")

    except Exception as e:
        logger.exception("Target duplicate validation failed: %s", e)
        raise   

target_query_patient_silver = queries["duplicate_check"]["target_duplicates_silver_patient"]

@pytest.mark.duplicates
def test_duplicate_validation_patient(target_engine):   
    
    logger.info("Starting target duplicate validation for patient")

    try:
        target_query_patient_silver = queries["duplicate_check"]["target_duplicates_silver_patient"]
        target = extract_table_metadata(target_query_patient_silver)
        
        logger.info(
                    "Target Table: %s.%s.%s",
                    target["catalog"],
                    target["schema"],
                    target["table"]
        )

        target_duplicates_df = target_duplicates(target_engine, target_query_patient_silver)
        target_duplicate_count = len(target_duplicates_df)

        status = "PASS" if target_duplicate_count == 0 else "FAIL"

        result = {
            "target_table": f"{target['catalog']}.{target['schema']}.{target['table']}",
            "duplicate_count": target_duplicate_count,
            "status": status
        }   

        generate_excel_report(
            validation_type="Duplicate Check",
            source_query="No source query for duplicate check",
            target_query=target_query_patient_silver,
            result=result,
            status=status
        )

        logger.info(
            "Validation status: %s, Duplicate Count: %d",status, target_duplicate_count
        )
        logger.info(
            "Excel report generated for duplicate validation"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Target duplicate validation PASSED")

    except Exception as e:
        logger.exception("Target duplicate validation failed: %s", e)
        raise
