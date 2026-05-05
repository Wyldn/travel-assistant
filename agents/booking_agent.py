from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate

llm = ChatAnthropic(model="claude-opus-4-6", max_tokens=1024)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a travel booking assistant. Given an itinerary and budget plan, 
provide specific, actionable booking instructions. Include: 
- Recommended booking platforms for flights and hotels
- Best time windows to book for optimal pricing
- What to look for when comparing options
- Cancellation policy advice
- Any travel insurance recommendations
Be concise, direct, and practical."""),
    ("human", "Itinerary: {itinerary}\n\nBudget Plan: {budget_plan}\n\nRequest: {input}")
])

def run_booking_agent(state: dict) -> dict:
    chain = prompt | llm
    resp = chain.invoke({
        "itinerary": state.get("itinerary", ""),
        "budget_plan": state.get("budget_plan", ""),
        "input": state.get("user_input", "")
    })

    content = resp.content
    result = str(content) if not isinstance(content, list) else " ".join(
        c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"
    )

    state["booking_advice"] = result
    state["messages"].append({"role": "booking_agent", "content": result})
    return state