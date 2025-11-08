# merger/merge_pdf.py
# Author: Yu Fan Mei
# Version 2.1
# Merges all PDF files in the 'input' folder into a single PDF in the 'output' folder.

import os
from PyPDF2 import PdfMerger

def merge_pdfs(base_path, input_folder='input', output_folder='output', base_name='Merged Documents'):
    # Full paths for input and output folders
    input_path = os.path.join(base_path, input_folder)
    output_path = os.path.join(base_path, output_folder)

    # Get all PDF files in input folder (in filesystem order)
    pdf_files = [f for f in os.listdir(input_path) if f.lower().endswith('.pdf')]

    if not pdf_files:
        print('No PDF files found in the input folder.')
        return

    # Create output folder if it doesn't exist
    os.makedirs(output_path, exist_ok=True)

    # Determine output filename (handle duplicates)
    output_filename = os.path.join(output_path, f'{base_name}.pdf')
    counter = 1
    while os.path.exists(output_filename):
        output_filename = os.path.join(output_path, f'{base_name} ({counter}).pdf')
        counter += 1

    # Merge the PDFs
    merger = PdfMerger()
    for pdf in pdf_files:
        path = os.path.join(input_path, pdf)
        merger.append(path)
    merger.write(output_filename)
    merger.close()

    print(f'Merged {len(pdf_files)} files into "{output_filename}"')


if __name__ == '__main__':
    # Get the folder where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    merge_pdfs(script_dir)
