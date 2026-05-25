import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_classic import hub
from .tools import get_all_tools

# Load environment variables
load_dotenv()

# Initialize LLM (Groq is excellent for speed and free tier)
llm = ChatGroq(
    temperature=0.7, 
    model_name="llama-3.3-70b-versatile", # High-quality model replacement
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# Get tools
tools = get_all_tools()

from langchain_core.prompts import PromptTemplate

# Define the Prompt manually to avoid network issues with hub.pull
template = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Current conversation history:
{chat_history}

Question: {input}
Thought:{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)

# Create the agent
agent = create_react_agent(llm, tools, prompt)

# Create the executor with intermediate steps enabled
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True, 
    handle_parsing_errors=True,
    return_intermediate_steps=True
)

def run_agent_query(query: str, chat_history: list = None, pdf_path: str = None):
    """Executes a query through the agent with memory, logs, and optional PDF context."""
    try:
        # Format chat history for the prompt
        formatted_history = ""
        if chat_history:
            for entry in chat_history:
                formatted_history += f"User: {entry['user']}\nAI: {entry['ai']}\n"

        # Add PDF context to the query if available
        final_query = query
        if pdf_path:
            final_query = f"I have uploaded a PDF document at path: '{pdf_path}'. Use the PDFReader tool with this exact path if you need to analyze it.\n\nUser Question: {query}"

        response = agent_executor.invoke({
            "input": final_query,
            "chat_history": formatted_history
        })
        
        return {
            "output": response.get("output", "I couldn't find an answer."),
            "logs": response.get("intermediate_steps", [])
        }
    except Exception as e:
        return {"error": str(e)}
