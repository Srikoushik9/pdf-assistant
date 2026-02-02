print("Testing imports step by step...")

print("1. Importing FastAPI...")
from fastapi import FastAPI, File, UploadFile, Form
print("   OK")

print("2. Importing tempfile...")
import tempfile
print("   OK")

print("3. Importing dotenv...")
from dotenv import load_dotenv
print("   OK")

print("4. Importing from pdf...")
from pdf import load_pdf
print("   OK")

print("5. Importing from agent...")
from agent import pdf_tool, create_agent, output_parser
print("   OK")

print("6. Calling load_dotenv()...")
load_dotenv()
print("   OK")

print("7. Creating FastAPI app...")
app = FastAPI()
print("   OK")

print("ALL IMPORTS SUCCESSFUL!")
print(f"app = {app}")
