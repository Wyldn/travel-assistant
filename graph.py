from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from agents.itinerary_agent import run_itinerary_agent
from agents.budget_agent import run_budget_agent
from agents.booking_agent import run_booking_agent

class TravelState(TypedDict):
    user_input: str
    messages: List[dict]
    itinerary: str
    budget_plan: str
    booking_advice: str

def build_graph():
    g = StateGraph(TravelState)

    g.add_node("itinerary_agent", run_itinerary_agent)
    g.add_node("budget_agent", run_budget_agent)
    g.add_node("booking_agent", run_booking_agent)

    g.set_entry_point("itinerary_agent")
    g.add_edge("itinerary_agent", "budget_agent")
    g.add_edge("budget_agent", "booking_agent")
    g.add_edge("booking_agent", END)

    return g.compile()