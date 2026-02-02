from docx import Document
from docx.shared import Pt, Inches
from langchain_community.document_loaders import PyPDFLoader


def pdf_to_word(pdf_path: str, output_path: str):
    """Convert PDF to Word document"""
    # Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    
    # Create Word document
    doc = Document()
    
    # Add title
    title = doc.add_heading('Converted PDF Document', 0)
    
    # Add each page content
    for i, page in enumerate(documents, 1):
        # Add page header
        doc.add_heading(f'Page {i}', level=1)
        
        # Add page content
        doc.add_paragraph(page.page_content)
        
        # Add page break except for last page
        if i < len(documents):
            doc.add_page_break()
    
    # Save document
    doc.save(output_path)
    
    return output_path
