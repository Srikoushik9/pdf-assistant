import os
import tempfile
from langchain_core.tools import Tool
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from llm_config import get_llm
from pdf_converter import pdf_to_word


class PDFResponse(BaseModel):
    answer: str = Field(description="The response to the user's request")
    file_path: str = Field(default="", description="Path to generated file if any")

output_parser = PydanticOutputParser(pydantic_object=PDFResponse)


def create_pdf_tools(pdf_text: str, pdf_path: str):
    """
    Create tools for PDF operations
    
    Args:
        pdf_text: Extracted text content from PDF
        pdf_path: Path to the PDF file
    
    Returns:
        List of tools for the agent
    """
    
    # Tool 1: Answer questions about PDF
    def answer_question(question: str) -> str:
        """Use this tool to answer specific questions about the PDF content"""
        return f"PDF Content:\n{pdf_text}\n\nQuestion: {question}"
    
    # Tool 2: Summarize PDF
    def summarize_pdf(request: str) -> str:
        """Use this tool when the user asks for a summary of the PDF"""
        llm = get_llm(temperature=0.3)
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a summarization expert. Provide a comprehensive yet concise summary."),
            ("user", "Summarize this PDF content:\n\n{content}")
        ])
        chain = prompt | llm
        response = chain.invoke({"content": pdf_text})
        return response.content
    
    # Tool 3: Convert PDF to Word
    def convert_to_word(request: str) -> str:
        """Use this tool when the user wants to convert the PDF to a Word document"""
        output_filename = 'converted.docx'
        output_path = os.path.join(tempfile.gettempdir(), output_filename)
        pdf_to_word(pdf_path, output_path)
        return f"WORD_FILE:{output_path}"
    
    tools = [
        Tool(
            name="AnswerQuestion",
            func=answer_question,
            description="Use this to answer specific questions about the PDF content. Input should be the user's question."
        ),
        Tool(
            name="SummarizePDF",
            func=summarize_pdf,
            description="Use this to summarize the PDF content. Input can be 'summarize' or the user's request."
        ),
        Tool(
            name="ConvertToWord",
            func=convert_to_word,
            description="Use this to convert the PDF to a Word document. Input can be 'convert' or the user's request."
        )
    ]
    
    return tools


def create_unified_agent(pdf_text: str, pdf_path: str):
    """
    Create a unified agent that can chat, summarize, and convert PDFs
    
    Args:
        pdf_text: Extracted text from PDF
        pdf_path: Path to the PDF file
    
    Returns:
        A LangChain chain configured to handle all PDF operations
    """
    llm = get_llm(temperature=0.7)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a versatile PDF Assistant that can:
1. Answer questions about the PDF content
2. Summarize the PDF
3. Convert the PDF to Word format

Analyze the user's request and provide an appropriate response.

For questions: Answer based on the PDF content provided.
For summaries: Provide a comprehensive summary of the main points.
For conversion: Confirm the conversion and provide file information.

Your response must be in the following JSON format:
{format_instructions}

PDF Content:
{pdf_content}"""),
        ("user", "{input}")
    ])

    chain = prompt | llm
    
    return chain



