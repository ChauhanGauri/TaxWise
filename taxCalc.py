import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(page_title="TaxWise | Advanced Analytics", layout="wide")

# --- UI STYLING (MODERN HIERARCHY) ---
st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle at 50% -20%, #2a1b3d, #0e1117 90%);
        background-attachment: fixed;
        color: #e0e6ed;
        font-family: 'Inter', sans-serif;
    }
    .hero-section { padding: 3rem 0 1rem 0; text-align: center; }
    .main-title {
        background: linear-gradient(90deg, #7928ca, #00f2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900; font-size: 3.2rem; margin-bottom: 0.5rem;
    }
    .sub-title { color: #8b949e; font-size: 1rem; letter-spacing: 2px; text-transform: uppercase; }
    
    /* Recommendation Card */
    .verdict-card {
        background: rgba(121, 40, 202, 0.1);
        border: 1px solid #7928ca;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        margin: 20px 0;
    }

    div[data-testid="stMetric"] {
        background: rgba(23, 28, 36, 0.6);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(121, 40, 202, 0.3);
        border-radius: 20px;
        padding: 20px !important;
    }
    
    .graph-container {
        margin-top: 2rem;
        padding: 2rem;
        background: rgba(255, 255, 255, 0.02);
        border-radius: 24px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# --- CORE LOGIC (FY 2025-26) ---
def calc_tax_new(income):
    taxable = max(0, income - 75000)
    if taxable <= 1200000: return 0
    tax = 0
    slabs = [(400000, 800000, 0.05), (800000, 1200000, 0.10), 
             (1200000, 1600000, 0.15), (1600000, 2000000, 0.20),
             (2000000, 2400000, 0.25), (2400000, float('inf'), 0.30)]
    for low, up, rate in slabs:
        if taxable > low:
            tax += (min(taxable, up) - low) * rate
    return round(tax * 1.04, 2)

def calc_tax_old(income, ded):
    taxable = max(0, income - (50000 + ded))
    if taxable <= 500000: return 0
    tax = 0
    if taxable > 250000: tax += min(taxable - 250000, 250000) * 0.05
    if taxable > 500000: tax += min(taxable - 500000, 500000) * 0.20
    if taxable > 1000000: tax += (taxable - 1000000) * 0.30
    return round(tax * 1.04, 2)

# --- APP LAYOUT ---
st.markdown("<div class='hero-section'><h1 class='main-title'>TAXWISE INTELLIGENCE</h1><p class='sub-title'>Fiscal Year 2025-26 • Analysis Engine</p></div>", unsafe_allow_html=True)


# --- USER INPUTS ---
with st.container():
    col_a, col_b, col_c = st.columns([1, 4, 1])
    with col_b:
        salary = st.select_slider("Annual Gross Salary (₹)", options=[i for i in range(500000, 5050000, 50000)])
        deductions = st.slider("Investment Portfolio (80C, HRA, Medical, etc.)", 0, 1000000, step=10000)

# Only show results if both inputs are provided (salary > 0 or not None)
if salary and deductions is not None:
    tax_n = calc_tax_new(salary)
    tax_o = calc_tax_old(salary, deductions)
    savings = abs(tax_n - tax_o)
    best_regime = "NEW REGIME" if tax_n <= tax_o else "OLD REGIME"

    # Metric Row
    st.write("###")
    m1, m2, m3 = st.columns(3)
    m1.metric("ESTIMATED TAX", f"₹{min(tax_n, tax_o):,.0f}")
    m2.metric("MONTHLY IN-HAND", f"₹{(salary - min(tax_n, tax_o))/12:,.0f}")
    m3.metric("TAX EFFICIENCY", f"{((salary - min(tax_n, tax_o))/salary)*100:.1f}%")

    # VERDICT CARD
    st.markdown(f"""
        <div class='verdict-card'>
            <h3 style='color: #00f2ff; margin:0;'>STRATEGY: CHOOSE {best_regime}</h3>
            <p style='margin:5px 0 0 0;'>You optimize your liquidity by <b>₹{savings:,.0f}</b> annually using this regime.</p>
        </div>
        """, unsafe_allow_html=True)

    # Analysis Split
    col_left, col_right = st.columns([1.5, 1])

    with col_left:
        st.markdown("<div class='graph-container'>", unsafe_allow_html=True)
        st.subheader("💰 Side-by-Side Comparison")
        comparison_data = {
            "Feature": ["Basic Exemption", "Standard Deduction", "Tax Rebate (87A)", "Tax Payable"],
            "New Regime": ["₹4,00,000", "₹75,000", "Up to ₹12L Income", f"₹{tax_n:,.0f}"],
            "Old Regime": ["₹2,50,000", "₹50,000", "Up to ₹5L Income", f"₹{tax_o:,.0f}"]
        }
        st.table(pd.DataFrame(comparison_data))
        
        # Insight logic
        if tax_n < tax_o:
            st.info(f"💡 To make the Old Regime better, you need total deductions of approx. **₹{(salary-tax_n/0.3 if salary > 1500000 else 400000):,.0f}**.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown("<div class='graph-container'>", unsafe_allow_html=True)
        st.subheader("Wallet Allocation")
        take_home = salary - min(tax_n, tax_o)
        pie_df = pd.DataFrame({
            "Type": ["Net Pay", "Tax", "Standard Ded."],
            "Value": [take_home - 75000, min(tax_n, tax_o), 75000]
        })
        fig = px.pie(pie_df, values='Value', names='Type', hole=0.6, color_discrete_sequence=['#00f2ff', '#7928ca', '#30363d'])
        fig.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0), paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

st.caption("TaxWise • Terminal Session v4.2 • AY 2026-27 Data")