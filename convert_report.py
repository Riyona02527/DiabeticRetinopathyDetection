import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_markdown_paragraph(doc, text):
    """
    Adds a paragraph to the document, handling bold text (**text**).
    """
    p = doc.add_paragraph()
    
    # Split by bold markers
    parts = re.split(r'(\*\*.*?\*\*)', text)
    
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2])
            run.bold = True
        else:
            p.add_run(part)
    return p

def convert_markdown_to_docx(input_file, output_file):
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    in_table = False
    table_lines = []

    for line in lines:
        line = line.strip()
        
        # Skip empty lines if not in table
        if not line and not in_table:
            continue

        # Handle Tables
        if line.startswith('|'):
            in_table = True
            table_lines.append(line)
            continue
        elif in_table:
            # End of table
            in_table = False
            # Process table
            if len(table_lines) > 2: # Header, separator, data
                # Parse header
                headers = [h.strip() for h in table_lines[0].strip('|').split('|')]
                
                table = doc.add_table(rows=1, cols=len(headers))
                table.style = 'Table Grid'
                hdr_cells = table.rows[0].cells
                for i, header in enumerate(headers):
                    hdr_cells[i].text = header.replace('**', '') # Remove bold from header for simplicity
                    for paragraph in hdr_cells[i].paragraphs:
                        for run in paragraph.runs:
                            run.bold = True

                # Parse rows (skip separator line 1)
                for row_line in table_lines[2:]:
                    row_data = [d.strip() for d in row_line.strip('|').split('|')]
                    # Ensure row has same number of columns
                    if len(row_data) == len(headers):
                        row_cells = table.add_row().cells
                        for i, data in enumerate(row_data):
                            # Handle bold in cells
                            if '**' in data:
                                # Simple bold handling for cells
                                clean_data = data.replace('**', '')
                                row_cells[i].text = clean_data
                                # Ideally we'd use the paragraph adder but this is quick
                                for paragraph in row_cells[i].paragraphs:
                                    for run in paragraph.runs:
                                        run.bold = True # Make whole cell bold if it had bold markers? 
                                        # Actually, let's just strip markers for now to be safe or keep it simple.
                                        # The report uses bold in table for Chapter numbers.
                            else:
                                row_cells[i].text = data
            
            table_lines = []
            doc.add_paragraph() # Spacer

        # Handle Headers
        if line.startswith('#'):
            level = len(line.split()[0])
            text = line.lstrip('#').strip()
            doc.add_heading(text, level=min(level, 9))
        
        # Handle Horizontal Rule
        elif line.startswith('---'):
            doc.add_page_break()
            
        # Handle Lists
        elif line.startswith('* '):
            p = doc.add_paragraph(line[2:], style='List Bullet')
            
        elif line.startswith('1. '): # Simple numbered list detection
             # docx doesn't have a simple 'add list item' that auto-numbers easily without style config
             # We'll just use List Number style
             text = line.split('.', 1)[1].strip()
             doc.add_paragraph(text, style='List Number')

        # Handle Normal Text
        else:
            add_markdown_paragraph(doc, line)

    doc.save(output_file)
    print(f"Successfully converted {input_file} to {output_file}")

if __name__ == "__main__":
    convert_markdown_to_docx("Project_Report.md", "Project_Report.docx")
