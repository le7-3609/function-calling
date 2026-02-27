from google import genai
from google.genai import types
from google.genai import errors as genai_errors
import todo_service
import json
import os
from dotenv import load_dotenv
from exceptions import MissingAPIKeyError, UnknownFunctionError


load_dotenv()

_api_key = os.getenv("GEMINI_API_KEY")
if not _api_key:
    raise MissingAPIKeyError()

client = genai.Client(api_key=_api_key)

tools = [
    types.Tool(
        function_declarations=[
            types.FunctionDeclaration(
                name="get_tasks",
                description="Retrieves a list of tasks. Can filter by status, task_type, start_date, or end_date",
                parameters={
                    "type": "object",
                    "properties": {
                        "status": {
                            "type": "string",
                            "description": "Filter by task status (e.g., 'active', 'completed', 'pending')",
                        },
                        "task_type": {
                            "type": "string",
                            "description": "Filter by task type (e.g., 'work', 'personal', 'urgent')",
                        },
                        "start_date": {
                            "type": "string",
                            "description": "Filter by start date (format: YYYY-MM-DD)",
                        },
                        "end_date": {
                            "type": "string",
                            "description": "Filter by end date (format: YYYY-MM-DD)",
                        },
                    },
                },
            ),
            types.FunctionDeclaration(
                name="add_task",
                description="Adds a new task to the system. Status is automatically set to 'pending' and a unique code is auto-generated.",
                parameters={
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Title of the task"},
                        "description": {
                            "type": "string",
                            "description": "Detailed description of the task",
                        },
                        "task_type": {
                            "type": "string",
                            "description": "Type of task (e.g., 'work', 'personal', 'urgent')",
                        },
                        "start_date": {
                            "type": "string",
                            "description": "Start date of the task (format: YYYY-MM-DD)",
                        },
                        "end_date": {
                            "type": "string",
                            "description": "End date/deadline of the task (format: YYYY-MM-DD)",
                        },
                    },
                    "required": ["title"],
                },
            ),
            types.FunctionDeclaration(
                name="update_task",
                description="Update a task. Requires a task code.if code doesnt provide call get_tasks() and find the similar task",
                parameters={
                    "type": "object",
                    "properties": {
                        "code": {"type": "string"},
                        "status": {"type": "string"},
                        "title": {"type": "string"},
                    },
                    "required": ["title"],
                },
            ),
            types.FunctionDeclaration(
                name="delete_task",
                description="Deletes a task by its code.if code doesnt provide call get_tasks() and find the similar task",
                parameters={
                    "type": "object",
                    "properties": {
                        "code": {
                            "type": "string",
                            "description": "Unique identifier of the task to delete",
                        }
                    },
                    "required": ["code"],
                },
            ),
        ]
    )
]

FUNCTIONS = {
    "get_tasks": todo_service.get_tasks,
    "add_task": todo_service.add_task,
    "update_task": todo_service.update_task,
    "delete_task": todo_service.delete_task,
}

def _call_gemini(contents, use_tools=True):
    """
    Helper function to call Gemini API

    Args:
        contents: The content to send (string or list)
        use_tools: Whether to include function calling tools

    Returns:
        Response object from Gemini
    """
    config_params = {"temperature": 0.7}

    if use_tools:
        config_params["tools"] = tools

    return client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=contents,
        config=types.GenerateContentConfig(**config_params),
    )


def agent(query: str) -> str:
    while True:
        response = _call_gemini(query, use_tools=True)

        part = response.candidates[0].content.parts[0]

        if hasattr(part, "function_call") and part.function_call:
            function_call = part.function_call
            function_name = function_call.name
            function_args = dict(function_call.args)

            print(f"🤖 AI decided to call: {function_name}")
            print(f"📝 With arguments: {function_args}")

            func = FUNCTIONS.get(function_name)
            if func is None:
                raise UnknownFunctionError(function_name)

            result = func(**function_args)
            print(f"✅ Function result: {result}")

            result_text = f"Function '{function_name}' returned: {json.dumps(result, ensure_ascii=False)}"
            prompt = f"User asked: {query}\n\nFunction result: {result_text}\n\nPlease provide a natural, friendly response to the user."

            final_response = _call_gemini(prompt, use_tools=False)

            return final_response.text

        else:
            return response.text


