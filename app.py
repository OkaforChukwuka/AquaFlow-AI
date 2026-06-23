import streamlit as st
from supabase_client import supabase
import google.generativeai as genai
import os
from dotenv import load_dotenv

# =========================
# GEMINI SETUP
# =========================

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

# =========================
# PAGE TITLE
# =========================

st.title("🐟 AquaFlow AI")
st.subheader("Aquaculture Intelligence Platform")

st.caption(
    "Built by Okafor Chukwuka Anslem | Data Analyst | AI & Aquaculture Innovator"
)
# =========================
# LOAD DATA FROM SUPABASE
# =========================

response = supabase.table("ponds").select("*").execute()

ponds = response.data

# =========================
# DASHBOARD METRICS
# =========================

total_ponds = len(ponds)

total_stock = sum(
    pond.get("stock_quantity", 0)
    for pond in ponds
)

active_ponds = len(
    [
        pond
        for pond in ponds
        if pond.get("pond_status") == "Active"
    ]
)

fish_types = len(
    set(
        pond.get("fish_type")
        for pond in ponds
        if pond.get("fish_type")
    )
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Ponds", total_ponds)
col2.metric("Fish Stock", total_stock)
col3.metric("Active Ponds", active_ponds)
col4.metric("Fish Types", fish_types)

# =========================
# POND REGISTRATION
# =========================

st.divider()

st.subheader("➕ Register New Pond")

pond_name = st.text_input("Pond Name")

fish_type = st.selectbox(
    "Fish Type",
    ["Catfish", "Tilapia", "Heteroclarias"]
)

stock_quantity = st.number_input(
    "Stock Quantity",
    min_value=0
)

avg_weight = st.number_input(
    "Average Weight (kg)",
    min_value=0.0
)

status = st.selectbox(
    "Pond Status",
    ["Active", "Harvested", "Maintenance"]
)

if st.button("Add Pond"):

    data = {
        "pond_name": pond_name,
        "fish_type": fish_type,
        "stock_quantity": stock_quantity,
        "avg_weight_kg": avg_weight,
        "pond_status": status
    }

    supabase.table("ponds").insert(data).execute()

    st.success("✅ Pond Added Successfully!")

# =========================
# POND RECORDS
# =========================

st.divider()

st.subheader("📋 Pond Records")

st.dataframe(ponds)

# =========================
# AI ASSISTANT
# =========================

st.divider()

st.subheader("🤖 AquaFlow AI Assistant")

farm_data = str(ponds)

user_question = st.text_area(
    "Ask AquaFlow AI anything about your farm"
)

if st.button("Ask AI"):

    prompt = f"""
    You are an aquaculture business consultant.

    Farm Data:
    {farm_data}

    User Question:
    {user_question}

    Provide a short, professional business answer.
    """

    response = model.generate_content(prompt)

    st.success("AI Analysis Complete")

    st.write(response.text)