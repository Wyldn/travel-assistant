from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from tools.search_tools import search_attractions, get_local_tips

llm = ChatAnthropic(model="claude-opus-4-5", max_tokens=1024)
tools = [search_attractions, get_local_tips]
llm_with_tools = llm.bind_tools(tools)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert travel itinerary planner. Your job is to create 
detailed, day-by-day travel itineraries. Use the available tools to find attractions 
and local tips. Be specific, practical, and enthusiastic. Format your itinerary 
clearly with each day broken down into morning, afternoon, and evening activities."""),
    ("human", "{input}")
])

def run_itinerary_agent(state: dict) -> dict:
    user_input = state.get("user_input", "")
    chain = prompt | llm_with_tools
    resp = chain.invoke({"input": user_input})

    # handle tool calls simply by extracting text
    content = resp.content
    if isinstance(content, list):
        text_parts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
        result = " ".join(text_parts) or "Itinerary generated — see details above."
    else:
        result = str(content)

    state["itinerary"] = result
    state["messages"].append({"role": "itinerary_agent", "content": result})
    return state
