from typing import TypedDict,Annotated
from pydantic import BaseModel,Field,field_validator
from datetime import datetime
from langchain_core.messages import BaseMessage
import dateparser
from langgraph.graph import add_messages
from typing import List
class Query(BaseModel):
    messages:Annotated[List[BaseMessage],add_messages]

    
class Task(BaseModel):
    name: str = Field(..., description="Name of the task")
    description: str = Field(..., description="Detailed description of the task")
    time: datetime = Field(..., description="Scheduled time of the task")

   