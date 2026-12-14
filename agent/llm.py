import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.1-flash-lite"


def convert_tools(mcp_tools):
    declarations = []

    for tool in mcp_tools:
        declaration = types.FunctionDeclaration(
            name=tool.name,
            description=tool.description,
            parameters_json_schema=tool.input_schema
        )

        declarations.append(declaration)

    return types.Tool(function_declarations=declarations)