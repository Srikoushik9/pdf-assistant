# PDF Assistant API

A FastAPI service that accepts a PDF and a natural-language request to:

- Answer questions about the PDF
- Summarize the PDF
- Convert the PDF to a Word document (.docx)

## Features

- Single endpoint: `/pdf-assistant`
- Handles Q&A, summarization, and PDF → Word conversion
- Uses LangChain with an OpenRouter-compatible LLM

## Requirements

- Python 3.9+
- An OpenRouter API key

## Setup

1) Create and activate a virtual environment.
2) Install dependencies:

   pip install -r requirements.txt

3) Create a `.env` file in the project root with:

   OPENROUTER_API_KEY=your_key_here

## Run the API

Use Uvicorn to start the server:

uvicorn main:app --reload

The API will be available at:

- http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## API Usage

### POST /pdf-assistant

Form-data fields:

- `pdf`: The PDF file to upload
- `request`: Your request text (question, summary, or convert)

Examples of `request`:

- "What is the main topic of this document?"
- "Summarize this PDF"
- "Convert this to Word"

### Example (curl)

curl -X POST "http://127.0.0.1:8000/pdf-assistant" \
  -F "pdf=@/path/to/file.pdf" \
  -F "request=Summarize this PDF"

If the request is a conversion, the response will be a `.docx` file download.
If the request is Q&A or summary, the response JSON looks like:

{
  "answer": "..."
}

## Project Structure

- main.py: FastAPI app and `/pdf-assistant` endpoint
- agent.py: LangChain prompt and routing logic
- pdf.py: PDF loader
- pdf_converter.py: PDF → Word conversion
- llm_config.py: LLM configuration
- requirements.txt: Python dependencies

## Notes

- The server stores uploaded PDFs temporarily and deletes them after processing.
- Word conversions are saved to the OS temp directory before being returned.
