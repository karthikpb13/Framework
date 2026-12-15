
import os

from datetime import datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

from utils.query_metadata import extract_table_metadata


def generate_excel_report(
    validation_type,
    source_query,
    target_query,
    result,
    status
):

    # Source metadata extraction
    if (
        source_query
        and source_query.strip().lower() != "no source query for duplicate check"
    ):
        source = extract_table_metadata(source_query)
    else:
        source = {
            "catalog": "N/A",
            "schema": "N/A",
            "table": "N/A"
        }

    # Target metadata extraction
    target = extract_table_metadata(target_query)

    # Convert dictionary result into readable text
    if isinstance(result, dict):
        result = str(result)

    data = [
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        validation_type,

        source["catalog"],
        source["schema"],
        source["table"],

        target["catalog"],
        target["schema"],
        target["table"],

        source_query if source_query else "N/A",
        target_query,

        result,
        status
    ]

    headers = [
        "Execution Time",
        "Validation Type",
        "Source Catalog",
        "Source Schema",
        "Source Table",
        "Target Catalog",
        "Target Schema",
        "Target Table",
        "Source SQL Query",
        "Target SQL Query",
        "Result",
        "Status"
    ]

    # Create results directory
    os.makedirs("results", exist_ok=True)

    file_path = "results/ETL_Validation_Report.xlsx"

    sheet_name = "Validation Results"

    # Load existing workbook or create a new one
    if os.path.exists(file_path):
        wb = load_workbook(file_path)
        ws = (
            wb[sheet_name]
            if sheet_name in wb.sheetnames
            else wb.create_sheet(sheet_name)
        )
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_name

    # Add headers if worksheet is empty
    if ws.max_row == 1 and ws.cell(row=1, column=1).value is None:

        for col_num, header in enumerate(headers, start=1):
            ws.cell(
                row=1,
                column=col_num,
                value=header
            )

    # Append validation result
    ws.append(data)

    # Apply formatting
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )

    thin_border = Border(
        bottom=Side(style="thin", color="D9E2F3")
    )

    # Header formatting
    for cell in ws[1]:

        cell.fill = header_fill
        cell.font = header_font

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    # Column widths
    column_widths = {
        "A": 20,
        "B": 20,
        "C": 20,
        "D": 20,
        "E": 25,
        "F": 20,
        "G": 20,
        "H": 25,
        "I": 55,
        "J": 55,
        "K": 40,
        "L": 15
    }

    for column, width in column_widths.items():
        ws.column_dimensions[column].width = width

    # Format all data rows
    for row in ws.iter_rows(min_row=2):

        for cell in row:

            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True
            )

            cell.border = thin_border

        ws.row_dimensions[row[0].row].height = 90

        # Status formatting
        status_cell = row[11]

        if status_cell.value == "PASS":

            status_cell.fill = PatternFill(
                fill_type="solid",
                fgColor="C6EFCE"
            )

            status_cell.font = Font(
                color="006100",
                bold=True
            )

        elif status_cell.value == "FAIL":

            status_cell.fill = PatternFill(
                fill_type="solid",
                fgColor="FFC7CE"
            )

            status_cell.font = Font(
                color="9C0006",
                bold=True
            )

    # Worksheet settings
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.sheet_view.showGridLines = False
    ws.row_dimensions[1].height = 30

    # Save workbook
    wb.save(file_path)

    return os.path.abspath(file_path)
