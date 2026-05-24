import openpyxl
import os


def get_test_data(sheet_name, row_index=1):
    """Read a single row from the specified sheet. row_index is 1-based (data rows, excluding header)."""
    file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'test_data', 'test_data.xlsx')
    wb = openpyxl.load_workbook(file_path)
    ws = wb[sheet_name]

    headers = [cell.value for cell in ws[1]]
    row = ws[row_index + 1]  # +1 to skip header
    data = {headers[i]: str(row[i].value) if row[i].value is not None else '' for i in range(len(headers))}
    wb.close()
    return data


def get_all_test_data(sheet_name):
    """Read all rows from the specified sheet as list of dicts."""
    file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'test_data', 'test_data.xlsx')
    wb = openpyxl.load_workbook(file_path)
    ws = wb[sheet_name]

    headers = [cell.value for cell in ws[1]]
    data = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if any(row):
            data.append({headers[i]: str(row[i]) if row[i] is not None else '' for i in range(len(headers))})
    wb.close()
    return data
