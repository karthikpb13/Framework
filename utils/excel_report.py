
import pandas as pd
import os

from datetime import datetime
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

from utils.query_metadata import extract_table_metadata


def generate_excel_report(
    validation_type,
    source_query,
    target_query,
    result,
    status
):

    source = extract_table_metadata(source_query)
    target = extract_table_metadata(target_query)

    data = {
        "Execution Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Validation Type": validation_type,

        "Source Catalog": source["catalog"],
        "Source Schema": source["schema"],
        "Source Table": source["table"],

        "Target Catalog": target["catalog"],
        "Target Schema": target["schema"],
        "Target Table": target["table"],

        "Source SQL Query": source_query,
        "Target SQL Query": target_query,

        "Result": result,
        "Status": status
    }

    df = pd.DataFrame([data])

    os.makedirs("results", exist_ok=True)

    file_path = "results/ETL_Validation_Report.xlsx"

    # Append one validation result to the same worksheet
    if os.path.exists(file_path):

        with pd.ExcelWriter(
            file_path,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="overlay"
        ) as writer:

            existing_df = pd.read_excel(
                file_path,
                sheet_name="Validation Results"
            )

            df.to_excel(
                writer,
                sheet_name="Validation Results",
                index=False,
                header=False,
                startrow=len(existing_df) + 1
            )

    else:

        df.to_excel(
            file_path,
            index=False,
            sheet_name="Validation Results"
        )

    # Apply formatting to the complete worksheet
    wb = load_workbook(file_path)
    ws = wb["Validation Results"]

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

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    column_widths = {
        "A": 20, "B": 20,
        "C": 20, "D": 20,
        "E": 25, "F": 20,
        "G": 20, "H": 25,
        "I": 55, "J": 55,
        "K": 40, "L": 15
    }

    for column, width in column_widths.items():
        ws.column_dimensions[column].width = width

    for row in ws.iter_rows(min_row=2):

        for cell in row:
            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True
            )
            cell.border = thin_border

        ws.row_dimensions[row[0].row].height = 90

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

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.sheet_view.showGridLines = False
    ws.row_dimensions[1].height = 30

    wb.save(file_path)

    return os.path.abspath(file_path)
