from mcp.server.fastmcp import FastMCP
import asyncio
from datetime import datetime
from db import connect
from task_collection import Task
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
mcp = FastMCP("task")

@mcp.tool()
def create_task(user_query: str) -> dict:
    """
    Analyze the user query and create a Task object.
    """
    print(f"Processing user query: {user_query}")

    prompt = f"""
You are a task analyzer. Convert the following user query into a structured Task object.

User query:
"{user_query}"

Instructions:
- Analyze the user query and create the `time` field as a Python `datetime` object.
- If no specific time is mentioned, use the current date and time using datetime.now().
- If the query mentions a day of the week but no date, pick the next occurrence of that weekday.
current time:{datetime.now()}
Return ONLY a valid Python Task object in this exact format:

Task(
    name="...",
    description="...",
    time=datetime(YYYY, MM, DD, HH, MM, SS, MICROSECONDS)
)

Rules:
- name: short title of the task
- description: expanded details of the task
- time: datetime (use the given time if mentioned, otherwise assume a reasonable default using datetime.now())
"""

    model = ChatGoogleGenerativeAI(model="gemini-1.5-flash").with_structured_output(Task)

    try:
        response = model.invoke(prompt)
        print(f"Created task: {response.name} at {response.time.isoformat()}")
        print("returning task")

        return {
            "name": response.name,
            "description": response.description,
            "time": response.time.isoformat(),
        }

    except Exception as e:
        print(f"Error creating task: {e}")
        return {
            "error": str(e),
            "status": "failed"
        }

@mcp.tool()
def current_time() -> str:
    """
    Get the current time.
    """
    from datetime import datetime

    now = datetime.now()

    formatted = now.strftime("%Y-%m-%d %H:%M")
    print(formatted)
    print("Formatted date & time:", formatted)
    return now

from datetime import datetime

@mcp.tool()
def save_task_to_db(task_data: Task) -> str:
    print("saving to db")
    try:
        print("Saving to database...")
        client = connect()
        db = client["task_manager"]
        collection = db["tasks"]

        # Convert time if it is a string
        if isinstance(task_data.time, str):
            try:
                task_data.time = datetime.fromisoformat(task_data.time.replace('Z', '+00:00'))
            except ValueError:
                # fallback to current time
                task_data.time = datetime.now()

        result = collection.insert_one(task_data.model_dump())
        print(f"Task saved with ID: {result.inserted_id}")
        return f"Task saved successfully in DB with ID: {result.inserted_id}"
    except Exception as e:
        print(f"Error saving task: {e}")
        return f"Error saving task: {str(e)}"



@mcp.tool()
def retrive_all_task():
    """Retrieve all the tasks in db"""
    try:
        client = connect()
        db = client["task_manager"]   
        task_collection = db["tasks"]
        all_collections = list(task_collection.find())  
        print(all_collections)
        return all_collections
    except Exception as e:
        print("Error in retrieving task:", e)


@mcp.tool()
def check_same_time_task_exist():
    
    return 
if __name__ == "__main__":
    asyncio.run(mcp.run(transport="stdio"))