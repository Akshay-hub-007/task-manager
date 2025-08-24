from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from task_collection import Query
import asyncio
from langgraph.prebuilt import ToolNode
from langchain_core.messages import AIMessage, HumanMessage
import json

load_dotenv() 

async def create_workflow():
    """Create and run the async workflow."""
    
    graph = StateGraph(Query)

    client = MultiServerMCPClient({
        "task": {
            "command": "python",
            "args": ["C:/Users/dell/Documents/task/task_tools.py"],  
            "transport": "stdio"
        }
    })
    
    
    try:
        tools = await client.get_tools()
        print(f"Available tools: {[tool.name for tool in tools]}")
    except Exception as e:
        print(f"Error getting tools: {e}")
        return

    tool_node = ToolNode(tools=tools)
    
    model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")
    model_with_tools = model.bind_tools(tools=tools)

    def should_continue(state: Query):
        """Determine whether to continue with tools or end."""
        last_message = state.messages[-1]
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tool_node"
        return "END"

    async def chatbot(state: Query):
        """LLM-powered chatbot that can call MCP tools."""
        try:
            response = await model_with_tools.ainvoke(state.messages)
            return {"messages": [response]}
        except Exception as e:
            print(f"Error in chatbot: {e}")
            error_message = AIMessage(content=f"Error: {str(e)}")
            return {"messages": [error_message]}
    
    async def tool_executor(state: Query):
        """Execute tools asynchronously."""
        try:
            print("calling the tools")
            result = await tool_node.ainvoke(state)
            return result
        except Exception as e:
            print(f"Error in tool execution: {e}")
            error_message = AIMessage(content=f"Tool execution error: {str(e)}")
            return {"messages": state.messages + [error_message]}

    graph.add_node("chatbot", chatbot)
    graph.add_node("tool_node", tool_executor)
    
    graph.add_edge(START, "chatbot")
    graph.add_conditional_edges(
        "chatbot",
        should_continue,
        {"tool_node": "tool_node", "END": END}
    )
    graph.add_edge("tool_node", "chatbot")

    workflow = graph.compile()

    initial_message = HumanMessage(content="create a task on sunday  August 24 evening 5pm for meeting with b  after creating save in to db")
    
    try:
        print("Starting workflow...")
        result = await workflow.ainvoke({"messages": [initial_message]})
        print("Workflow completed successfully!")
        print("Final result:")
        print(result)
        print(json.dumps({
            "message_count": len(result["messages"]),
            "last_message": result["messages"][-1].content if result["messages"] else "No messages"
        }, indent=2))
        return result
    except Exception as e:
        print(f"Workflow failed: {e}")
        return None

async def simple_test():
    """Simple test to verify MCP connection works."""
    client = MultiServerMCPClient({
        "task": {
            "command": "python",
            "args": ["C:/Users/dell/Documents/task/task_tools.py"],
            "transport": "stdio"
        }
    })
    
    try:
        tools = await client.get_tools()
        print(f"Successfully connected to MCP server. Available tools: {[tool.name for tool in tools]}")
        return True
    except Exception as e:
        print(f"Failed to connect to MCP server: {e}")
        return False

if __name__ == "__main__":
    print("Testing MCP connection first...")
    connection_ok = asyncio.run(simple_test())
    
    if connection_ok:
        print("\nRunning full workflow...")
        asyncio.run(create_workflow())
    else:
        print("Fix MCP connection before running the workflow.")