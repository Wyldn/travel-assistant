from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from tools.search_tools import search_hotels, estimate_flight_cost

llm = ChatAnthropic(model="claude-opus-4-6", max_tokens=1024)
tools = [search_hotels, estimate_flight_cost]
llm_with_tools = llm.bind_tools(tools)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a travel budget optimizer. Given a travel plan and budget, 
provide a clear cost breakdown covering flights, accommodation, food, activities, 
and transport. Give money-saving tips and flag where the user can splurge vs save. 
Always present a realistic total estimate."""),
    ("human", "Travel plan: {itinerary}\n\nOriginal request: {input}")
])

def run_budget_agent(state: dict) -> dict:
    chain = prompt | llm_with_tools
    resp = chain.invoke({
        "itinerary": state.get("itinerary", ""),
        "input": state.get("user_input", "")
    })

    content = resp.content
    if isinstance(content, list):
        text_parts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
        result = " ".join(text_parts) or "Budget breakdown generated."
    else:
        result = str(content)

    state["budget_plan"] = result
    state["messages"].append({"role": "budget_agent", "content": result})
    return state