import streamlit as st
from dotenv import load_dotenv
from graph import build_graph

load_dotenv()

st.set_page_config(page_title="AI Travel Assistant", page_icon="✈️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #080b14; color: #e8eaf6; }
.main .block-container { padding-top: 2rem; max-width: 1100px; }

/* sidebar */
[data-testid="stSidebar"] {
    background: #0e1120;
    border-right: 1px solid rgba(255,255,255,0.06);
}
[data-testid="stSidebar"] * { color: #c8cee8 !important; }

/* hero banner */
.hero {
    background: linear-gradient(135deg, rgba(64,220,180,0.08) 0%, rgba(123,111,255,0.08) 100%);
    border: 1px solid rgba(64,220,180,0.15);
    border-radius: 20px;
    padding: 36px 40px;
    margin-bottom: 28px;
}
.hero h1 { font-size: 2.2rem; font-weight: 800; letter-spacing: -1px;
            background: linear-gradient(135deg,#fff 0%,#40dcb4 50%,#7b6fff 100%);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            background-clip: text; margin: 0 0 6px; }
.hero p  { font-size: 14px; color: rgba(255,255,255,0.45); margin: 0; }
.byline  { font-size: 12px; color: rgba(255,255,255,0.25);
           margin-top: 14px; letter-spacing: .04em; }
.byline a { color: rgba(64,220,180,0.6); text-decoration: none; }
.byline a:hover { color: #40dcb4; }

/* agent output cards */
.agent-box {
    border-radius: 16px; padding: 24px 28px; margin: 16px 0;
    backdrop-filter: blur(10px);
}
.itinerary-box { background: rgba(64,220,180,0.05); border: 1px solid rgba(64,220,180,0.2); }
.budget-box    { background: rgba(123,111,255,0.05); border: 1px solid rgba(123,111,255,0.2); }
.booking-box   { background: rgba(255,160,80,0.05);  border: 1px solid rgba(255,160,80,0.2); }
.agent-label {
    font-size: 10px; font-weight: 700; letter-spacing: .12em;
    text-transform: uppercase; margin-bottom: 14px;
    display: flex; align-items: center; gap: 8px; opacity: .65;
}

/* feature cards */
.feature-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px; padding: 22px;
}
.feature-card h4 { font-size: 14px; font-weight: 600; margin: 0 0 6px; color: #e0e4f8; }
.feature-card p  { font-size: 13px; color: rgba(255,255,255,0.4); margin: 0; line-height: 1.6; }

/* metric overrides */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px; padding: 16px;
}

/* button */
.stButton > button {
    background: linear-gradient(135deg,#40dcb4,#7b6fff) !important;
    color: #fff !important; border: none !important;
    border-radius: 980px !important; font-weight: 600 !important;
    font-size: 14px !important; padding: 12px 0 !important;
    transition: opacity .2s !important;
}
.stButton > button:hover { opacity: .85 !important; }

/* divider */
hr { border-color: rgba(255,255,255,0.06) !important; }
</style>
""", unsafe_allow_html=True)

# Hero banner
st.markdown("""
<div class="hero">
  <h1>✈️ AI Travel Assistant</h1>
  <p>Three specialized AI agents collaborate in real-time to plan your perfect trip — itinerary, budget, and booking in one shot.</p>
  <div class="byline">Built by <a href="https://linkedin.com/in/rishimannava/" target="_blank">Rishikanth Mannava</a> · Powered by Claude + LangGraph</div>
</div>
""", unsafe_allow_html=True)
st.divider()

with st.sidebar:
    st.header("🗺️ Trip Details")
    destination = st.text_input("Destination", placeholder="e.g. Paris, Tokyo, Rome")
    origin      = st.text_input("Flying from", placeholder="e.g. Los Angeles")
    duration    = st.slider("Trip duration (days)", 1, 21, 7)
    budget      = st.select_slider("Total budget (USD)",
                    options=["$500","$1,000","$2,000","$3,000","$5,000","$7,500","$10,000+"],
                    value="$3,000")
    travel_style = st.multiselect("Travel style",
                    ["Culture & History","Food & Dining","Adventure","Relaxation","Nightlife","Shopping"],
                    default=["Culture & History","Food & Dining"])
    st.divider()
    go = st.button("🚀 Plan My Trip", use_container_width=True, type="primary")

if go:
    if not destination or not origin:
        st.warning("Please fill in your destination and origin city.")
    else:
        style_str = ", ".join(travel_style) if travel_style else "general sightseeing"
        user_input = (
            f"Plan a {duration}-day trip to {destination} departing from {origin}. "
            f"Total budget: {budget}. Travel style: {style_str}. "
            "Create a detailed day-by-day itinerary, full budget breakdown, and booking guidance."
        )

        with st.spinner("🤖 Agents are collaborating on your trip..."):
            graph = build_graph()
            result = graph.invoke({
                "user_input": user_input,
                "messages": [],
                "itinerary": "",
                "budget_plan": "",
                "booking_advice": ""
            })

        st.success("Your personalized travel plan is ready!")
        st.divider()

        col1, col2, col3 = st.columns(3)
        col1.metric("Destination", destination)
        col2.metric("Duration", f"{duration} days")
        col3.metric("Budget", budget)
        st.divider()

        st.markdown('<div class="agent-box itinerary-box">'
                    '<div class="agent-label">🗓️ Itinerary Agent</div>', unsafe_allow_html=True)
        st.markdown(result.get("itinerary", "No itinerary generated."))
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="agent-box budget-box">'
                    '<div class="agent-label">💰 Budget Agent</div>', unsafe_allow_html=True)
        st.markdown(result.get("budget_plan", "No budget plan generated."))
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="agent-box booking-box">'
                    '<div class="agent-label">🏨 Booking Agent</div>', unsafe_allow_html=True)
        st.markdown(result.get("booking_advice", "No booking advice generated."))
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown("### 👈 Fill in your trip details in the sidebar to get started")
    c1, c2, c3 = st.columns(3)
    c1.markdown('<div class="feature-card"><h4>🗓️ Itinerary Agent</h4><p>Builds a detailed day-by-day plan tailored to your travel style and interests.</p></div>', unsafe_allow_html=True)
    c2.markdown('<div class="feature-card"><h4>💰 Budget Agent</h4><p>Breaks down all costs and finds smart ways to stretch your budget further.</p></div>', unsafe_allow_html=True)
    c3.markdown('<div class="feature-card"><h4>🏨 Booking Agent</h4><p>Gives you platform-specific, actionable steps to book everything efficiently.</p></div>', unsafe_allow_html=True)
    st.markdown("<br><p style='text-align:center;font-size:12px;color:rgba(255,255,255,0.2)'>© 2025 Rishikanth Mannava</p>", unsafe_allow_html=True)