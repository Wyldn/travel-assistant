from langchain.tools import tool

@tool
def search_attractions(destination: str) -> str:
    """Search for top attractions in a destination."""
    attractions = {
        "paris": "Eiffel Tower, Louvre Museum, Notre-Dame Cathedral, Montmartre, Seine River Cruise",
        "tokyo": "Shibuya Crossing, Senso-ji Temple, Shinjuku Gyoen, teamLab Planets, Akihabara",
        "new york": "Central Park, Times Square, Statue of Liberty, MoMA, Brooklyn Bridge",
        "rome": "Colosseum, Vatican Museums, Trevi Fountain, Pantheon, Borghese Gallery",
        "barcelona": "Sagrada Familia, Park Güell, La Rambla, Gothic Quarter, Camp Nou",
    }
    key = destination.lower()
    for city, results in attractions.items():
        if city in key:
            return f"Top attractions in {destination}: {results}"
    return f"Popular attractions in {destination}: city center, local museums, historic landmarks, markets, and parks."

@tool
def search_hotels(destination: str, budget_per_night: str) -> str:
    """Search for hotels in a destination within a budget."""
    return (
        f"Hotels in {destination} around {budget_per_night}/night: "
        "1) Central Boutique Hotel (4-star, great location), "
        "2) Budget Inn Express (3-star, near transit), "
        "3) Luxury Grand Hotel (5-star, full amenities). "
        "Book early for best rates."
    )

@tool
def estimate_flight_cost(origin: str, destination: str) -> str:
    """Estimate flight costs between two cities."""
    return (
        f"Estimated flights from {origin} to {destination}: "
        "Economy $300-$800, Business $1,200-$3,000 round trip. "
        "Best prices found 6-8 weeks in advance. "
        "Check Google Flights, Kayak, or Skyscanner for live pricing."
    )

@tool
def get_local_tips(destination: str) -> str:
    """Get local travel tips for a destination."""
    return (
        f"Local tips for {destination}: "
        "1) Use public transit to save money, "
        "2) Visit popular sites early morning to avoid crowds, "
        "3) Try local street food for authentic cuisine, "
        "4) Download offline maps before you go, "
        "5) Learn a few basic phrases in the local language."
    )