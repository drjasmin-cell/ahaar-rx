%%writefile app.py
import streamlit as st
import pandas as pd
from datetime import datetime

# Page Configuration
st.set_page_config(page_title="Ahaar Rx", page_icon="🍏", layout="centered")

# Clinical Medical Styling
st.markdown("""
<style>
    .stButton>button { background-color: #0f5132 !important; color: white !important; border-radius: 8px !important; width: 100%; }
    .card-include { background-color: #e8f5e9; padding: 18px; border-radius: 12px; border-left: 6px solid #2e7d32; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    .card-avoid { background-color: #ffebee; padding: 18px; border-radius: 12px; border-left: 6px solid #c62828; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    .metric-box { background-color: #f0faf4; padding: 15px; border-radius: 10px; border: 1px solid #d1e7dd; text-align: center; }
    h4 { margin-top: 0px !important; color: #111111; }
</style>
""", unsafe_allow_html=True)

# App Headers
st.title("🍏 Ahaar Rx")
st.subheader("থলুৱা খাদ্য আৰু সুস্বাস্থ্য | Food as Medicine")
st.caption("⚕️ Clinical Functional Medicine Prototype | Designed for Guwahati, Assam")

# ---------------------------------------------------------
# PERSISTENT SESSION STATE (The App's Memory)
# ---------------------------------------------------------
if 'meal_history' not in st.session_state:
    st.session_state.meal_history = []
if 'water_glasses' not in st.session_state:
    st.session_state.water_glasses = 0

# ---------------------------------------------------------
# MODULE 1: CLINICAL RECOGNITION PROTOCOLS (LOCAL DATA)
# ---------------------------------------------------------
st.write("---")
PROTOCOL_MATRIX = {
    "Gut Dysbiosis & Leaky Gut (পেটৰ সমস্যা)": {
        "tagline": "Repairing the intestinal mucosal barrier and balancing the gut microbiome using native flora.",
        "include": [
            {"food": "Manimoni Leaf Extracts (মানিমুনি)", "compound": "Asiaticoside & Triterpenoids", "note": "Traditionally used across Assam; clinically shown to protect and accelerate deep mucosal layer recovery."},
            {"food": "Fermented Rice Water (পঁইতা ভাত / সৈতে ভাত)", "compound": "Short-Chain Fatty Acids & Resistant Starch", "note": "An exceptional local synbiotic source that safely lowers gut pH to optimize microbiome diversity."}
        ],
        "avoid": [
            {"food": "Processed Emulsifiers (Commercial Bakery Items)", "reason": "Detergent properties that directly peel away fragile protective intestinal mucus structures."},
            {"food": "Refined Flour / Maida Products", "reason": "Accelerates insulin spikes and fuels dysbiotic fungal/bacterial opportunistic growth spikes."}
        ]
    },
    "Metabolic Syndrome / High Blood Sugar (মধুমেহ)": {
        "tagline": "Upregulating insulin receptor sensitivity and flattening post-prandial glucose curves.",
        "include": [
            {"food": "Outenga / Elephant Apple (ঔটেঙা)", "compound": "Betulinic Acid & Polyphenols", "note": "Potent local choice. Inhibits alpha-glucosidase digestive enzymes to naturally curb blood sugar spikes after meals."},
            {"food": "Tita-Kerela / Bitter Gourd (তিতা কেৰেলা)", "compound": "Charantin & Polypeptide-p", "note": "Acts as an effective plant-derived insulin analogue to clear glucose from blood plasma efficiently."}
        ],
        "avoid": [
            {"food": "Unbuffered Joha / White Rice (Excessive Portions)", "reason": "High glycemic profile that overworks pancreatic beta cells when eaten empty without active vegetable fibers."},
            {"food": "Commercial Refined Seed Oils", "reason": "Oxidized omega-6 inputs that alter tissue cell walls, steadily worsening baseline insulin resistance."}
        ]
    }
}

selected_condition = st.selectbox("Select targeted physiological imbalance:", options=list(PROTOCOL_MATRIX.keys()))
protocol = PROTOCOL_MATRIX[selected_condition]
st.write(f"**Clinical Objective:** *{protocol['tagline']}*")

col1, col2 = st.columns(2)
with col1:
    st.markdown("### 🟢 Therapeutic Foods to Include")
    for item in protocol['include']:
        st.markdown(f'<div class="card-include"><h4>{item["food"]}</h4><p><b>Active Bioactive:</b> <code>{item["compound"]}</code></p><p>{item["note"]}</p></div>', unsafe_allow_html=True)
with col2:
    st.markdown("### 🔴 Foods to Limit / Avoid")
    for item in protocol['avoid']:
        st.markdown(f'<div class="card-avoid"><h4>{item["food"]}</h4><p><b>Pathophysiological Mechanism:</b> {item["reason"]}</p></div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# MODULE 2: INTERACTIVE MEAL LOGGER & HYDRATION TRACKER
# ---------------------------------------------------------
st.write("---")
st.markdown("### 📝 Daily Patient Health Tracking")

track_col1, track_col2 = st.columns(2)

with track_col1:
    st.markdown("#### 🍱 Patient Meal Logger")
    available_rx_foods = [item["food"] for item in protocol["include"]] + ["Other Wholesome Local Input"]
    
    patient_meal = st.selectbox("What did you eat for this meal?", options=available_rx_foods)
    meal_notes = st.text_input("Any notes? (e.g., 'no bloating felt', 'taken with boiled mash')")
    
    if st.button("Log Meal to Chart"):
        timestamp = datetime.now().strftime("%I:%M %p")
        st.session_state.meal_history.append({
            "Time": timestamp,
            "Target Imbalance": selected_condition.split(" (")[0],
            "Food Consumed": patient_meal,
            "Patient Notes": meal_notes if meal_notes else "None"
        })
        st.toast(f"✅ Saved: {patient_meal} logged successfully!")

with track_col2:
    st.markdown("#### 💧 Daily Hydration Metric")
    st.write("Functional medicine utilizes clean hydration targets to open tissue elimination channels.")
    
    sub_w1, sub_w2 = st.columns(2)
    with sub_w1:
        if st.button("➕ Add 1 Glass (250ml)"):
            st.session_state.water_glasses += 1
    with sub_w2:
        if st.button("➖ Remove 1 Glass") and st.session_state.water_glasses > 0:
            st.session_state.water_glasses -= 1
            
    total_ml = st.session_state.water_glasses * 250
    total_liters = total_ml / 1000
    
    st.markdown(f"""
    <div class="metric-box">
        <p style="margin:0; font-size: 0.9rem; color: #555;">Total Water Intake</p>
        <h2 style="margin:5px 0; color: #0f5132;">{st.session_state.water_glasses} Glasses</h2>
        <p style="margin:0; font-weight: bold; color: #2e7d32;">{total_liters:.2f} Liters / 2.5L Target</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# MODULE 3: ELECTRONIC HEALTH RECORD (EHR) PREVIEW
# ---------------------------------------------------------
if st.session_state.meal_history:
    st.write("---")
    st.markdown("### 📊 Clinical Dashboard View (EHR Data Matrix)")
    st.caption("Secure real-time data table updating seamlessly for clinic review:")
    
    df = pd.DataFrame(st.session_state.meal_history)
    st.dataframe(df, use_container_width=True, hide_index=True)
