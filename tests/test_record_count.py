
import pytest

from utils.validation import source_count, target_count
from utils.logger import get_logger
from utils.excel_report import generate_excel_report
from utils.query_metadata import extract_table_metadata
from utils.test_data_reader import get_test_queries


queries = get_test_queries()

source_query = queries["record_count"]["source_count"]
target_query = queries["record_count"]["target_count"]


logger = get_logger(
    "record_count",
    "logs/record_count.log"
)


@pytest.mark.record_count
def test_record_count(source_engine, target_engine):

    logger.info("Starting record count validation")

    try:

        source = extract_table_metadata(source_query)
        target = extract_table_metadata(target_query)

        logger.info(
            "Source Table: %s.%s.%s",
            source["catalog"],
            source["schema"],
            source["table"]
        )

        logger.info(
            "Target Table: %s.%s.%s",
            target["catalog"],
            target["schema"],
            target["table"]
        )

        source_records = source_count(source_engine)
        target_records = target_count(target_engine)

        logger.info("Source record count: %s", source_records)
        logger.info("Target record count: %s", target_records)

        status = (
            "PASS" if source_records == target_records else "FAIL"
        )

        result = (
            f"Source Count: {source_records}, "
            f"Target Count: {target_records}"
        )

        generate_excel_report(
            validation_type="Record Count",
            source_query=source_query,
            target_query=target_query,
            result=result,
            status=status
        )

        logger.info("Validation Status: %s", status)
        logger.info("Excel report generated")

        assert source_records == target_records, (
            f"Record count mismatch: "
            f"Source={source_records}, Target={target_records}"
        )

    except Exception as e:
        logger.exception("Record count validation error: %s", e)
        raise
