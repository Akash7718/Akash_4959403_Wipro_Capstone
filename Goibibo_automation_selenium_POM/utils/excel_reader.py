from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook


class ExcelReader:
    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def get_sheet_data(self, sheet_name: str) -> list[dict[str, str]]:
        workbook = load_workbook(self.file_path)
        sheet = workbook[sheet_name]
        headers = [str(cell.value).strip() for cell in sheet[1]]
        rows: list[dict[str, str]] = []

        for row in sheet.iter_rows(min_row=2, values_only=True):
            if all(value is None for value in row):
                continue
            rows.append(
                {
                    headers[index]: "" if value is None else str(value)
                    for index, value in enumerate(row)
                }
            )
        return rows

    def get_first_row(self, sheet_name: str) -> dict[str, str]:
        data = self.get_sheet_data(sheet_name)
        if not data:
            raise ValueError(f"No test data found in sheet: {sheet_name}")
        return data[0]

