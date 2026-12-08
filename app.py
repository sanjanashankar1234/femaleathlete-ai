import streamlit as st
import pandas as pd

st.set_page_config(page_title="FemAthlete AI | ACL & Injury Prevention", page_icon="🏐", layout="centered")

st.title("🏐 FemAthlete AI: Female Athlete Injury Prevention")
st.markdown(
    "Female athletes are **4–6x more likely** to experience non-contact ACL injuries than male athletes. "
    "Use this tool before practice to check your daily injury risk and get a targeted **FIFA 11+** warm-up."
)

st.divider()

# --- ATHLETE INPUTS ---
st.subheader("1. Daily Check-In")

col1, col2 = st.columns(2)
with col1:
    sport = st.selectbox("Primary Sport", ["Volleyball", "Gymnastics", "Soccer", "Basketball", "Track / Running"])
    current_hours = st.slider("Practice / Game Hours (This Week)", 1, 25, 10)
    avg_hours = st.slider("Normal Weekly Hours (Past 4-Week Avg)", 1, 25, 10)

with col2:
    cycle_phase = st.selectbox(
        "Menstrual Cycle Phase",
        [
            "Follicular (Days 6–11)",
            "Ovulatory (Days 12–16 — Peak Estrogen)",
            "Luteal (Days 17–28)",
            "Menstrual (Days 1–5)",
            "Prefer Not to Say / Irregular"
        ]
    )
    soreness = st.slider("Muscle Soreness & Fatigue (1 = Fresh, 10 = Exhausted)", 1, 10, 4)
    prior_injury = st.checkbox("History of knee, ankle, or hamstring injury")

# --- RISK CALCULATION ENGINE ---
acwr = round(current_hours / avg_hours, 2)
risk_score = 0
reasons = []

if acwr >= 1.5:
    risk_score += 35
    reasons.append(f"**Workload Spike (ACWR {acwr}):** Sudden jump in training hours increases soft-tissue strain.")
elif acwr >= 1.25:
    risk_score += 15
    reasons.append(f"**Moderate Workload Increase (ACWR {acwr}):** Training volume is slightly above your 4-week baseline.")

if "Ovulatory" in cycle_phase:
    risk_score += 25
    reasons.append("**Ovulatory Phase Window:** Peak estrogen levels can increase ACL ligament laxity—focus on knee alignment during jump landings.")
elif "Menstrual" in cycle_phase:
    risk_score += 10
    reasons.append("**Menstrual Phase:** Fatigue and inflammation may slightly slow neuromuscular reaction time.")

if soreness >= 7:
    risk_score += 25
    reasons.append(f"**High Fatigue ({soreness}/10):** Tired stabilizer muscles raise the risk of inward knee collapse (valgus).")
elif soreness >= 5:
    risk_score += 10

if sport in ["Volleyball", "Gymnastics", "Soccer", "Basketball"]:
    risk_score += 10

if prior_injury:
    risk_score += 15
    reasons.append("**Prior Injury History:** Previous lower-body injuries increase re-injury risk without targeted prehab.")

risk_score = min(risk_score, 100)

st.divider()

# --- RESULTS & WARM-UP OUTPUT ---
st.subheader("2. Your Injury Risk & Pre-Practice Protocol")

m1, m2 = st.columns(2)
m1.metric("Daily Risk Score", f"{risk_score} / 100")
m2.metric("Workload Ratio (ACWR)", f"{acwr}", help="Safe zone is 0.8 – 1.3. Above 1.5 indicates a spike.")

if risk_score >= 55:
    st.error("🔴 **HIGH RISK:** Prioritize neuromuscular control and soft-landing mechanics today.")
elif risk_score >= 30:
    st.warning("🟡 **MODERATE RISK:** Complete the full 5-minute dynamic prehab warm-up before jumping/cutting.")
else:
    st.success("🟢 **LOW RISK:** Great readiness! Maintain standard FIFA 11+ activation.")

if reasons:
    st.markdown("**Key Factors Flagged:**")
    for r in reasons:
        st.markdown(f"- {r}")

st.markdown("### 🏋️ Customized 5-Minute FIFA 11+ Warm-Up")
warmup_data = [
    {"Exercise": "1. Glute Bridge + Banded March", "Target": "Glute medius activation (prevents inward knee cave)", "Reps": "2 sets × 12 reps"},
    {"Exercise": "2. Nordic Hamstring Lowers", "Target": "Eccentric hamstring strength to protect the ACL", "Reps": "2 sets × 5 slow reps"},
    {"Exercise": "3. Single-Leg Balance + Ball Toss", "Target": "Ankle & knee proprioception / joint stability", "Reps": "30 sec per leg"},
    {"Exercise": "4. Soft-Landing Box/Vertical Jumps", "Target": "Quiet, aligned knee-over-toe landing mechanics", "Reps": "2 sets × 6 jumps"},
]
st.table(pd.DataFrame(warmup_data))

st.caption("Disclaimer: Educational sports-science tool built for female athletes. Not a substitute for medical diagnosis.")
