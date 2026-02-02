from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import FileResponse, JSONResponse
import tempfile
import os
from dotenv import load_dotenv

from pdf import load_pdf
from agent import create_unified_agent, output_parser

load_dotenv()

app = FastAPI()


@app.post("/pdf-assistant")
async def pdf_assistant(
    pdf: UploadFile = File(...),
    request: str = Form(..., description="Your request: ask a question, request a summary, or ask to convert to Word")
):
    """
    Unified PDF Assistant endpoint that can:
    - Answer questions about the PDF
    - Summarize the PDF content
    - Convert PDF to Word document
    
    Examples:
    - "What is the main topic of this document?"
    - "Summarize this PDF"
    - "Convert this to Word"
    """
    
    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
        temp_pdf.write(await pdf.read())
        temp_pdf_path = temp_pdf.name

    # Extract text from PDF
    documents = load_pdf(temp_pdf_path)
    pdf_text = "\n".join([doc.page_content for doc in documents])

    # Create unified agent
    agent = create_unified_agent(pdf_text, temp_pdf_path)

    # Detect if user wants Word conversion
    request_lower = request.lower()
    is_conversion = any(keyword in request_lower for keyword in ["convert", "word", "docx", ".docx"])

    if is_conversion:
        # Handle Word conversion
        from pdf_converter import pdf_to_word
        output_filename = pdf.filename.replace('.pdf', '.docx') if pdf.filename else 'converted.docx'
        output_path = os.path.join(tempfile.gettempdir(), output_filename)
        
        pdf_to_word(temp_pdf_path, output_path)
        
        # Clean up temp PDF
        os.unlink(temp_pdf_path)
        
        return FileResponse(
            output_path,
            media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            filename=output_filename
        )
    else:
        # Handle Q&A or summarization
        response = agent.invoke({
            "input": request,
            "pdf_content": pdf_text,
            "format_instructions": output_parser.get_format_instructions()
        })

        parsed_response = output_parser.parse(response.content)

        # Clean up temp file
        os.unlink(temp_pdf_path)

        return {"answer": parsed_response.answer}
