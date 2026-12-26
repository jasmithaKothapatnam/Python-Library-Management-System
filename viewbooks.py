from fpdf import FPDF
import sqlite3
import subprocess
import os

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "Books Report", 0, 1, 'C')

    #def chapter_title(self, title):
        #self.set_font("Arial", "B", 12)
        #self.cell(0, 10, title, 0, 1, 'L')
        #self.ln(10)

    def table_header(self, column_titles):
        self.set_font("Arial", "B", 12)
        self.cell(10, 10, column_titles[0], 1)
        self.cell(20, 10, column_titles[1], 1)
        self.cell(25, 10, column_titles[2], 1)
        self.cell(30, 10, column_titles[3], 1)
        self.cell(30, 10, column_titles[4], 1)
        self.cell(20, 10, column_titles[5], 1)
        self.cell(20, 10, column_titles[6], 1)
        self.cell(30, 10, column_titles[7], 1)
        self.ln()

    def table_row(self, row_data):
        self.set_font("Arial", "", 12)
        self.cell(10, 10, str(row_data[0]), 1)
        self.cell(20, 10, str(row_data[1]), 1)
        self.cell(25, 10, str(row_data[2]), 1)
        self.cell(30, 10, str(row_data[3]), 1)
        self.cell(30, 10, str(row_data[4]), 1)
        self.cell(20, 10, str(row_data[5]), 1)
        self.cell(20, 10, str(row_data[6]), 1)
        self.cell(30, 10, str(row_data[7]), 1)
        self.ln()

def generate_pdf_report(data):
    pdf = PDF()
    pdf.add_page()

    # Add a header and title
    #pdf.header()
    
    # Add table header
    column_titles = ["Id", "Book No", "Title", "Author","Publisher","Quantity","Issued","Issued date"]
    pdf.table_header(column_titles)
    
    # Add rows to the table
    for row in data:
        pdf.table_row(row)

    # Save the PDF to a file
    pdf.output("booksreport.pdf")
    file_path = 'C:/Users/Jasmitha/Desktop/LibraryManagement/booksreport.pdf'
    file_path = os.path.abspath(file_path)
    if os.name == 'nt':  # For Windows
        subprocess.run(['start', '', file_path], shell=True)
def report():
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select *from bookdetails"
        cur.execute(query)
        data=cur.fetchall()
        generate_pdf_report(data)
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()


