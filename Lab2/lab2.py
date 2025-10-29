import openpyxl as xl
from docx import Document
from fpdf import FPDF
import os

path = os.getcwd() + "/"
workbook = xl.load_workbook('Book2.xlsx')
sheet_1 = workbook.active


for row in range(2, sheet_1.max_row + 1):
    amount = sheet_1.cell(row, 2)
    price = sheet_1.cell(row, 3)
    sum_value = float(amount.value) * float(price.value)
    sum_cell = sheet_1.cell(row, 4)
    sum_cell.value = sum_value

workbook.save(f"{path}Book3.xlsx")
print(f"Excel file saved in {path}Book3.xlsx")


document = Document()
document.add_heading('Product report', level=1)
document.add_paragraph('Product report.')


table = document.add_table(rows=1, cols=4)
table.style = 'Table Grid'


hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Product Name'
hdr_cells[1].text = 'Amount'
hdr_cells[2].text = 'Price'
hdr_cells[3].text = 'Sum'

final_sum = 0
for row_idx in range(2, sheet_1.max_row + 1):
    name = sheet_1.cell(row_idx, 1)
    amount = sheet_1.cell(row_idx, 2)
    price = sheet_1.cell(row_idx, 3)
    sum_value = float(amount.value) * float(price.value)


    row_cells = table.add_row().cells
    row_cells[0].text = str(name.value)
    row_cells[1].text = str(amount.value)
    row_cells[2].text = str(price.value)
    row_cells[3].text = str(sum_value)

    final_sum += sum_value

document.add_paragraph(f'Total price = {final_sum}')

document.save(f'{path}automated_report.docx')
print(f"Word saved in {path}automated_report.docx")



pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", size=16)
pdf.cell(0, 10, txt="Product Report", ln=True, align='C')

pdf.set_font("Arial", size=12)

col_widths = [60, 30, 30, 40]
headers = ["Product Name", "Amount", "Price", "Sum"]

for i, header in enumerate(headers):
    pdf.cell(col_widths[i], 10, header, border=1)
pdf.ln()

final_sum = 0
for row_idx in range(2, sheet_1.max_row + 1):
    name = sheet_1.cell(row_idx, 1).value or ""
    amount = sheet_1.cell(row_idx, 2).value or 0
    price = sheet_1.cell(row_idx, 3).value or 0
    sum_value = float(amount) * float(price)
    final_sum += sum_value

    row_data = [
        str(name),
        str(amount),
        f"{price}",
        f"{sum_value}"
    ]

    for i, item in enumerate(row_data):
        pdf.cell(col_widths[i], 10, item, border=1)
    pdf.ln()

pdf.ln(5)
pdf.set_font("Arial", size=14)
pdf.cell(0, 20, f"Total price = {final_sum}")

pdf.output(f"{path}automated_report.pdf")
print(f"Pdf saved in {path}automated_report.pdf")