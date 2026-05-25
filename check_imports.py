import langchain
import langchain_community
import langchain_core

try:
    from langchain.agents import AgentExecutor
    print("AgentExecutor found in langchain.agents")
except ImportError:
    print("AgentExecutor NOT found in langchain.agents")

try:
    from langchain.agents.agent import AgentExecutor
    print("AgentExecutor found in langchain.agents.agent")
except ImportError:
    print("AgentExecutor NOT found in langchain.agents.agent")

try:
    from langchain_community.agents import AgentExecutor
    print("AgentExecutor found in langchain_community.agents")
except ImportError:
    print("AgentExecutor NOT found in langchain_community.agents")

try:
    from langchain.agents import create_react_agent
    print("create_react_agent found in langchain.agents")
except ImportError:
    print("create_react_agent NOT found in langchain.agents")

print("Langchain version:", langchain.__version__)
print("Langchain Community version:", langchain_community.__version__)
print("Langchain Core version:", langchain_core.__version__)
