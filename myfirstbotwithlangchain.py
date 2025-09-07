# Import relevant functionality
from langchain.chat_models import init_chat_model
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

# Create the agent
memory = MemorySaver()
model = ChatOpenAI(model="gpt-4o", temperature=0.2)
#model = init_chat_model("anthropic:claude-3-5-sonnet-latest")
search = TavilySearch(max_results=2, tavily_api_key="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")
tools = [search]
agent_executor = create_react_agent(model, tools, checkpointer=memory)

# Use the agent
config = {"configurable": {"thread_id": "abc123"}}

input_message = {
    "role": "user",
    "content": "What would be the temperature of Budapest for rest of the week?.",
}
for step in agent_executor.stream(
    {"messages": [input_message]}, config, stream_mode="values"
):
    step["messages"][-1].pretty_print()