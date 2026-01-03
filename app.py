import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
import plotly.express as px

# Load assets
patients = pd.read_csv("patients.csv")
trials = pd.read_csv("trials.csv")
risk_model = joblib.load("risk_model.pkl")

def eligibility_score(patient, trial):
    score = 0
    details = []
    
    if trial["min_age"] <= patient["age"] <= trial["max_age"]:
        score += 50
        details.append(("Age Range", "✓ Match", True))
    else:
        details.append(("Age Range", "✗ Mismatch", False))
    
    if patient["condition"] == trial["target_condition"]:
        score += 50
        details.append(("Condition", "✓ Match", True))
    else:
        details.append(("Condition", "✗ Mismatch", False))
    
    return score, details

def create_gauge_chart(value, title, color):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title, 'font': {'size': 16}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1},
            'bar': {'color': color},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 33], 'color': '#ffebee'},
                {'range': [33, 66], 'color': '#fff3e0'},
                {'range': [66, 100], 'color': '#e8f5e9'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    fig.update_layout(height=250, margin=dict(l=20, r=20, t=50, b=20))
    return fig

# Page config
st.set_page_config(
    page_title="MedTrialX - Clinical Trial Matching",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #1e88e5 0%, #00acc1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        color: #546e7a;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #1e88e5;
    }
    .info-box {
        background: #f5f5f5;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    .match-item {
        padding: 0.5rem;
        margin: 0.25rem 0;
        border-radius: 5px;
        background: white;
    }
    .match-success {
        border-left: 3px solid #4caf50;
    }
    .match-fail {
        border-left: 3px solid #f44336;
    }
    div[data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🧬 MedTrialX</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Driven Clinical Trial Optimization Platform</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("📋 Selection Panel")
    st.markdown("---")
    
    patient_id = st.selectbox(
        "Select Patient ID",
        patients["patient_id"],
        help="Choose a patient to analyze"
    )
    
    trial_id = st.selectbox(
        "Select Trial ID",
        trials["trial_id"],
        help="Choose a clinical trial"
    )
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    st.info(f"**Total Patients:** {len(patients)}")
    st.info(f"**Active Trials:** {len(trials)}")
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.caption("MedTrialX uses AI to match patients with clinical trials and predict dropout risk.")

# Get selected patient and trial
patient = patients[patients.patient_id == patient_id].iloc[0]
trial = trials[trials.trial_id == trial_id].iloc[0]

# Calculate metrics
eligibility, match_details = eligibility_score(patient, trial)
risk_pred = risk_model.predict([[patient["age"], patient["prior_trials"]]])[0]

# Main content
tab1, tab2, tab3 = st.tabs(["📊 Analysis", "👤 Patient Details", "🔬 Trial Details"])

with tab1:
    # Key Metrics Row
    st.subheader("Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Eligibility Score",
            value=f"{eligibility}%",
            delta="Acceptable" if eligibility >= 50 else "Review Required",
            delta_color="normal" if eligibility >= 50 else "inverse"
        )
    
    with col2:
        risk_label = "High Risk" if risk_pred else "Low Risk"
        st.metric(
            label="Dropout Risk",
            value=risk_label,
            delta="Monitor" if risk_pred else "Stable",
            delta_color="inverse" if risk_pred else "normal"
        )
    
    with col3:
        st.metric(
            label="Patient Age",
            value=f"{patient['age']} yrs"
        )
    
    with col4:
        st.metric(
            label="Prior Trials",
            value=int(patient["prior_trials"])
        )
    
    st.markdown("---")
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Eligibility Breakdown")
        gauge_color = "#4caf50" if eligibility >= 70 else "#ff9800" if eligibility >= 40 else "#f44336"
        fig = create_gauge_chart(eligibility, "Overall Score", gauge_color)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Match Criteria")
        for criteria, status, matched in match_details:
            css_class = "match-success" if matched else "match-fail"
            st.markdown(f'<div class="match-item {css_class}"><b>{criteria}:</b> {status}</div>', 
                       unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Risk factors
        st.markdown("**Risk Factors:**")
        if patient["age"] > 65:
            st.warning("⚠️ Patient age > 65 may increase dropout risk")
        if patient["prior_trials"] >= 3:
            st.warning("⚠️ Multiple prior trials detected")
        if not risk_pred and eligibility >= 70:
            st.success("✓ Optimal candidate profile")

with tab2:
    st.subheader("Patient Profile")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Demographics")
        st.info(f"**Patient ID:** {patient['patient_id']}")
        st.info(f"**Age:** {patient['age']} years")
        st.info(f"**Condition:** {patient['condition']}")
    
    with col2:
        st.markdown("### Clinical History")
        st.info(f"**Prior Trials:** {int(patient['prior_trials'])}")
        
        # Create a simple bar chart for prior trials
        fig = go.Figure(go.Bar(
            x=['Prior Trials'],
            y=[patient['prior_trials']],
            marker_color='#1e88e5',
            text=[int(patient['prior_trials'])],
            textposition='auto',
        ))
        fig.update_layout(
            height=200,
            showlegend=False,
            yaxis_title="Count",
            margin=dict(l=20, r=20, t=20, b=20)
        )
        st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("Trial Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Trial Details")
        st.info(f"**Trial ID:** {trial['trial_id']}")
        st.info(f"**Target Condition:** {trial['target_condition']}")
        st.info(f"**Phase:** Phase {trial.get('phase', 'N/A')}" if 'phase' in trial else "**Phase:** Not specified")
    
    with col2:
        st.markdown("### Eligibility Criteria")
        st.info(f"**Age Range:** {trial['min_age']} - {trial['max_age']} years")
        
        # Age range visualization
        fig = go.Figure()
        fig.add_trace(go.Bar(
            name='Age Range',
            x=['Min Age', 'Patient Age', 'Max Age'],
            y=[trial['min_age'], patient['age'], trial['max_age']],
            marker_color=['#90caf9', '#1e88e5', '#90caf9']
        ))
        fig.update_layout(
            height=250,
            showlegend=False,
            yaxis_title="Age (years)",
            margin=dict(l=20, r=20, t=20, b=20)
        )
        st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    if eligibility >= 70:
        st.success("✓ **Recommendation:** Highly suitable match")
    elif eligibility >= 40:
        st.warning("⚠️ **Recommendation:** Review required")
    else:
        st.error("✗ **Recommendation:** Not recommended")

with col2:
    if st.button("🔄 Generate Report", use_container_width=True):
        st.info("Report generation feature coming soon!")

with col3:
    if st.button("💾 Save Analysis", use_container_width=True):
        st.info("Save feature coming soon!")

st.caption("⚠️ Synthetic data used for demonstration purposes. Extendable to real clinical datasets with proper validation.")