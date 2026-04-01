# app_simple.py - MINIMAL WORKING VERSION (Demo Mode)
import streamlit as st
import pandas as pd
import numpy as np
import os

# Set page config FIRST
st.set_page_config(
    page_title="🎮 Churn Predictor",
    page_icon="🎮",
    layout="wide"
)

# Title
st.title("🎮 Player Churn Prediction System")
st.info("📊 **Demo Mode**: Using simulated predictions for demonstration. Run Phase 2 notebook to enable real ML predictions.")

# Simple input form
st.subheader("🔮 Predict Player Churn Risk")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 15, 60, 25)
    playtime = st.number_input("Play Time (Hours)", 0.0, 100.0, 15.0)
    sessions = st.number_input("Sessions Per Week", 0, 30, 10)

with col2:
    duration = st.number_input("Avg Session Duration (Minutes)", 0, 300, 60)
    level = st.number_input("Player Level", 1, 100, 30)
    achievements = st.number_input("Achievements Unlocked", 0, 100, 25)

# Calculate engineered features
engagement_intensity = playtime * sessions
progression_speed = level / (playtime + 1)
achievement_efficiency = achievements / (level + 1)
session_consistency = sessions * duration
engagement_ratio = playtime / (duration + 1)

# Demo prediction logic (without ML model)
def get_demo_churn_risk(age, playtime, sessions, duration, level, achievements):
    """Simulate churn probability based on engagement metrics"""
    base_risk = 0.25
    
    # Factors that increase churn risk
    if session_consistency < 300:
        base_risk += 0.25
    if sessions < 5:
        base_risk += 0.15
    if duration < 30:
        base_risk += 0.15
    if progression_speed < 1.0:
        base_risk += 0.10
    if playtime < 10:
        base_risk += 0.10
    if achievements < 10:
        base_risk += 0.05
    
    # Factors that decrease churn risk
    if achievement_efficiency > 0.5:
        base_risk -= 0.10
    if level > 50:
        base_risk -= 0.10
    
    return min(max(base_risk, 0.05), 0.95)

# Prediction button
if st.button("🔮 Predict Churn Risk", type="primary", use_container_width=True):
    prob = get_demo_churn_risk(age, playtime, sessions, duration, level, achievements)
    
    # Display result
    st.markdown("### 📊 Prediction Result")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if prob > 0.7:
            st.error(f"🔴 **HIGH RISK** - Likely to Churn")
        elif prob > 0.4:
            st.warning(f"🟡 **MEDIUM RISK** - At Risk")
        else:
            st.success(f"🟢 **LOW RISK** - Active Player")
    
    with col2:
        st.metric("Churn Probability", f"{prob:.1%}")
    
    # Display input summary
    st.markdown("---")
    st.subheader("📈 Player Profile Summary")
    
    summary_data = {
        "Age": age,
        "Play Time (hours)": playtime,
        "Sessions/Week": sessions,
        "Avg Duration (min)": duration,
        "Player Level": level,
        "Achievements": achievements,
        "Engagement Intensity": f"{engagement_intensity:.1f}",
        "Progression Speed": f"{progression_speed:.2f}",
        "Achievement Efficiency": f"{achievement_efficiency:.2f}",
        "Session Consistency": f"{session_consistency:.1f}",
    }
    
    st.table(pd.DataFrame(list(summary_data.items()), columns=["Metric", "Value"]))
    
    # Risk factors
    st.markdown("### 🔍 Key Risk Factors")
    risk_factors = []
    if session_consistency < 300:
        risk_factors.append("⚠️ Low session consistency (erratic play patterns)")
    if sessions < 5:
        risk_factors.append("⚠️ Declining session frequency (<5/week)")
    if duration < 30:
        risk_factors.append("⚠️ Short session duration (<30 mins)")
    if progression_speed < 1.0:
        risk_factors.append("⚠️ Slow progression speed (<1 level/hour)")
    if playtime < 10:
        risk_factors.append("⚠️ Low total playtime")
    
    if risk_factors:
        for factor in risk_factors:
            st.markdown(f"• {factor}")
    else:
        st.success("✅ No major risk factors detected")
    
    # Intervention recommendations
    st.markdown("### 💡 Recommended Actions")
    if prob > 0.7:
        st.markdown("""
        - 🎁 Send personalized reward (free cosmetic item)
        - 📧 Trigger re-engagement email with exclusive content
        - 👥 Suggest joining active guild/community
        - 🎮 Recommend new content matching playstyle
        """)
    elif prob > 0.4:
        st.markdown("""
        - 📊 Monitor engagement metrics closely over next 7 days
        - 🎯 Offer small incentive for daily login streak
        - 💬 Send personalized message from community manager
        """)
    else:
        st.markdown("""
        - ✅ Player is engaged - maintain current experience
        - 📈 Consider upsell opportunities for premium content
        """)
    
    # Risk factors
    st.markdown("### 🔍 Risk Factors")
    if session_consistency < 300:
        st.warning("⚠️ Low session consistency (erratic play patterns)")
    if sessions < 5:
        st.warning("⚠️ Declining session frequency (<5/week)")
    if duration < 30:
        st.warning("⚠️ Short session duration (<30 mins)")
    
    st.info("💡 **Session consistency is the #1 churn predictor** (SHAP=55.39)")

# Footer
st.markdown("---")
st.caption("🎮 Gaming Churn Prediction System | Student: Chayma Ellejmi")