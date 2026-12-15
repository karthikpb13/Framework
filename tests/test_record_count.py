# import pytest


# from utils.validation import source_count, target_count
# from utils.logger import get_logger
# from utils.excel_report import generate_excel_report
# from utils.query_metadata import extract_table_metadata
# from utils.test_data_reader import get_test_queries


# queries = get_test_queries()

# source_query_supplier_raw = queries["record_count"]["source_count_supplier_raw"]
# target_query_supplier_silver = queries["record_count"]["target_count_supplier_silver"]


# logger = get_logger(
#     "record_count",
#     "logs/record_count.log"
# )


# @pytest.mark.record_count
# def test_record_count_supplier_raw_silver(source_engine, target_engine):

#     logger.info("Starting record count validation for Supplier Raw to Silver")

#     try:

#         source = extract_table_metadata(source_query_supplier_raw)
#         target = extract_table_metadata(target_query_supplier_silver)

#         logger.info(
#             "Source Table: %s.%s.%s",
#             source["catalog"],
#             source["schema"],
#             source["table"]
#         )

#         logger.info(
#             "Target Table: %s.%s.%s",
#             target["catalog"],
#             target["schema"],
#             target["table"]
#         )

#         source_records = source_count(source_engine, source_query_supplier_raw)
#         target_records = target_count(target_engine, target_query_supplier_silver)

#         logger.info("Source record count Supplier Raw: %s", source_records)
#         logger.info("Target record count Supplier Silver: %s", target_records)

#         status = (
#             "PASS" if source_records == target_records else "FAIL"
#         )

#         result = (
#             f"Source Count Supplier Raw: {source_records}, "
#             f"Target Count Supplier Silver: {target_records}"
#         )

#         generate_excel_report(
#             validation_type="Record Count",
#             source_query=source_query_supplier_raw,
#             target_query=target_query_supplier_silver,
#             result=result,
#             status=status
#         )

#         logger.info("Validation Status: %s", status)
#         logger.info("Excel report generated")

#         assert source_records == target_records, (
#             f"Record count mismatch for Supplier Raw to Silver: "
#             f"Source={source_records}, Target={target_records}"
#         )

#     except Exception as e:
#         logger.exception("Record count validation error for Supplier Raw to Silver: %s", e)
#         raise


# source_query_inventory_raw = queries["record_count"]["source_count_inventory_raw"]
# target_query_inventory_silver = queries["record_count"]["target_count_inventory_silver"]


# @pytest.mark.record_count
# def test_record_count_inventory_raw_silver(source_engine, target_engine):

#     logger.info("Starting record count validation between Inventory Raw and Silver")

#     try:
#         source = extract_table_metadata(source_query_inventory_raw)
#         target = extract_table_metadata(target_query_inventory_silver)

#         logger.info(
#             "Source Table: %s.%s.%s",
#             source["catalog"],
#             source["schema"],
#             source["table"]
#         )

#         logger.info(
#             "Target Table: %s.%s.%s",
#             target["catalog"],
#             target["schema"],
#             target["table"]
#         )

#         source_records = source_count(
#             source_engine,
#             source_query_inventory_raw
#         )

#         target_records = target_count(
#             target_engine,
#             target_query_inventory_silver
#         )

#         logger.info("Source record count Inventory Raw: %s", source_records)
#         logger.info("Target record count Inventory Silver: %s", target_records)

#         status = "PASS" if source_records == target_records else "FAIL"

#         result = (
#             f"Source Count Inventory Raw: {source_records}, "
#             f"Target Count Inventory Silver: {target_records}"
#         )

#         generate_excel_report(
#             validation_type="Record Count",
#             source_query=source_query_inventory_raw,
#             target_query=target_query_inventory_silver,
#             result=result,
#             status=status
#         )

#         logger.info("Validation Status: %s", status)
#         logger.info("Excel report generated")

#         assert source_records == target_records, (
#             f"Record count mismatch for Inventory Raw to Silver: "
#             f"Source={source_records}, Target={target_records}"
#         )

#     except Exception as e:
#         logger.exception(
#             "Record count validation error for Inventory Raw to Silver: %s",
#             e
#         )
#         raise


# @pytest.mark.record_count
# def test_record_count_sales_raw_silver(source_engine, target_engine):
#     logger.info("Starting record count validation between Sales Raw and Silver")

#     try:
#         source_query_sales_raw = queries["record_count"]["source_count_sales_raw"]
#         target_query_sales_silver = queries["record_count"]["target_count_sales_silver"]

#         source = extract_table_metadata(source_query_sales_raw)
#         target = extract_table_metadata(target_query_sales_silver)

#         logger.info(
#             "Source Table: %s.%s.%s",
#             source["catalog"],
#             source["schema"],
#             source["table"]
#         )

#         logger.info(
#             "Target Table: %s.%s.%s",
#             target["catalog"],
#             target["schema"],
#             target["table"]
#         )

#         source_records = source_count(
#             source_engine,
#             source_query_sales_raw
#         )

#         target_records = target_count(
#             target_engine,
#             target_query_sales_silver
#         )

#         logger.info("Source record count Sales Raw: %s", source_records)
#         logger.info("Target record count Sales Silver: %s", target_records)

#         status = "PASS" if source_records == target_records else "FAIL"

#         result = (
#             f"Source Count Sales Raw: {source_records}, "
#             f"Target Count Sales Silver: {target_records}"
#         )

#         generate_excel_report(
#             validation_type="Record Count",
#             source_query=source_query_sales_raw,
#             target_query=target_query_sales_silver,
#             result=result,
#             status=status
#         )

#         logger.info("Validation Status: %s", status)
#         logger.info("Excel report generated")

#         assert source_records == target_records, (
#             f"Record count mismatch for Sales Raw to Silver: "
#             f"Source={source_records}, Target={target_records}"
#         )

#     except Exception as e:
#         logger.exception(
#             "Record count validation error for Sales Raw to Silver: %s",
#             e
#         )
#         raise


# @pytest.mark.record_count
# def test_record_count_store_raw_silver(source_engine, target_engine):

#     logger.info("Starting record count validation between Store Raw and Silver")

#     try:
#         source_query_store_raw = queries["record_count"]["source_count_store_raw"]
#         target_query_store_silver = queries["record_count"]["target_count_store_silver"]

#         source = extract_table_metadata(source_query_store_raw)
#         target = extract_table_metadata(target_query_store_silver)

#         logger.info(
#             "Source Table: %s.%s.%s",
#             source["catalog"],
#             source["schema"],
#             source["table"]
#         )

#         logger.info(
#             "Target Table: %s.%s.%s",
#             target["catalog"],
#             target["schema"],
#             target["table"]
#         )

#         source_records = source_count(
#             source_engine,
#             source_query_store_raw
#         )

#         target_records = target_count(
#             target_engine,
#             target_query_store_silver
#         )

#         logger.info("Source record count Store Raw: %s", source_records)
#         logger.info("Target record count Store Silver: %s", target_records)

#         status = "PASS" if source_records == target_records else "FAIL"

#         result = (
#             f"Source Count Store Raw: {source_records}, "
#             f"Target Count Store Silver: {target_records}"
#         )

#         generate_excel_report(
#             validation_type="Record Count",
#             source_query=source_query_store_raw,
#             target_query=target_query_store_silver,
#             result=result,
#             status=status
#         )

#         logger.info("Validation Status: %s", status)
#         logger.info("Excel report generated")

#         assert source_records == target_records, (
#             f"Record count mismatch for Store Raw to Silver: "
#             f"Source={source_records}, Target={target_records}"
#         )

#     except Exception as e:
#         logger.exception(
#             "Record count validation error for Store Raw to Silver: %s",
#             e
#         )
#         raise
# @pytest.mark.record_count
# def test_record_count_product_raw_silver(source_engine, target_engine):
#     logger.info("Starting record count validation between Product Raw and Silver")

#     try:
#         source_query_product_raw = queries["record_count"]["source_count_product_raw"]
#         target_query_product_silver = queries["record_count"]["target_count_product_silver"]

#         source = extract_table_metadata(source_query_product_raw)
#         target = extract_table_metadata(target_query_product_silver)

#         logger.info(
#             "Source Table: %s.%s.%s",
#             source["catalog"],
#             source["schema"],
#             source["table"]
#         )

#         logger.info(
#             "Target Table: %s.%s.%s",
#             target["catalog"],
#             target["schema"],
#             target["table"]
#         )

#         source_records = source_count(
#             source_engine,
#             source_query_product_raw
#         )

#         target_records = target_count(
#             target_engine,
#             target_query_product_silver
#         )

#         logger.info("Source record count Product Raw: %s", source_records)
#         logger.info("Target record count Product Silver: %s", target_records)

#         status = "PASS" if source_records == target_records else "FAIL"

#         result = (
#             f"Source Count Product Raw: {source_records}, "
#             f"Target Count Product Silver: {target_records}"
#         )

#         generate_excel_report(
#             validation_type="Record Count",
#             source_query=source_query_product_raw,
#             target_query=target_query_product_silver,
#             result=result,
#             status=status
#         )

#         logger.info("Validation Status: %s", status)
#         logger.info("Excel report generated")

#         assert source_records == target_records, (
#             f"Record count mismatch for Product Raw to Silver: "
#             f"Source={source_records}, Target={target_records}"
#         )

#     except Exception as e:
#         logger.exception(
#             "Record count validation error for Product Raw to Silver: %s",
#             e
#         )
#         raise
# @pytest.mark.record_count
# def test_record_count_patient_raw_silver(source_engine, target_engine):
#     logger.info("Starting record count validation between Patient Raw and Silver")

#     try:
#         source_query_patient_raw = queries["record_count"]["source_count_patient_raw"]
#         target_query_patient_silver = queries["record_count"]["target_count_patient_silver"]

#         source = extract_table_metadata(source_query_patient_raw)
#         target = extract_table_metadata(target_query_patient_silver)

#         logger.info(
#             "Source Table: %s.%s.%s",
#             source["catalog"],
#             source["schema"],
#             source["table"]
#         )

#         logger.info(
#             "Target Table: %s.%s.%s",
#             target["catalog"],
#             target["schema"],
#             target["table"]
#         )

#         source_records = source_count(
#             source_engine,
#             source_query_patient_raw
#         )

#         target_records = target_count(
#             target_engine,
#             target_query_patient_silver
#         )

#         logger.info("Source record count Patient Raw: %s", source_records)
#         logger.info("Target record count Patient Silver: %s", target_records)

#         status = "PASS" if source_records == target_records else "FAIL"

#         result = (
#             f"Source Count Patient Raw: {source_records}, "
#             f"Target Count Patient Silver: {target_records}"
#         )

#         generate_excel_report(
#             validation_type="Record Count",
#             source_query=source_query_patient_raw,
#             target_query=target_query_patient_silver,
#             result=result,
#             status=status
#         )

#         logger.info("Validation Status: %s", status)
#         logger.info("Excel report generated")

#         assert source_records == target_records, (
#             f"Record count mismatch for Patient Raw to Silver: "
#             f"Source={source_records}, Target={target_records}"
#         )

#     except Exception as e:
#         logger.exception(
#             "Record count validation error for Patient Raw to Silver: %s",
#             e
#         )
#         raise
