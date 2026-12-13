
import pytest

from utils.validation import source_duplicates, target_duplicates
from utils.logger import get_logger
from utils.excel_report import generate_excel_report


logger = get_logger(
    "duplicate_check",
    "logs/duplicate_check.log"
)


@pytest.mark.duplicates
def test_duplicate_validation(source_engine, target_engine):

    logger.info("Starting duplicate validation")

    try:

        source_duplicate_df = source_duplicates(source_engine)
        target_duplicate_df = target_duplicates(target_engine)

        source_duplicate_count = len(source_duplicate_df)
        target_duplicate_count = len(target_duplicate_df)

        logger.info(f"Source duplicate records: {source_duplicate_count}")
        logger.info(f"Target duplicate records: {target_duplicate_count}")

        status = (
            "PASS"
            if source_duplicate_count == 0 and target_duplicate_count == 0
            else "FAIL"
        )

        result = (
            f"Source Duplicates: {source_duplicate_count}, "
            f"Target Duplicates: {target_duplicate_count}"
        )

        generate_excel_report(
            validation_type="Duplicate Check",
            source_catalog="source_catalog",
            source_schema="source_schema",
            source_table="source_table",
            target_catalog="target_catalog",
            target_schema="target_schema",
            target_table="target_table",
            result=result,
            status=status
        )

        assert source_duplicate_count == 0, (
            f"Duplicates found in source: {source_duplicate_count}"
        )

        assert target_duplicate_count == 0, (
            f"Duplicates found in target: {target_duplicate_count}"
        )

        logger.info("Duplicate validation PASSED")

    except AssertionError:

        logger.error("Duplicate validation FAILED")
        raise

    except Exception as e:

        logger.exception(f"Duplicate validation encountered an error: {e}")
        raise
