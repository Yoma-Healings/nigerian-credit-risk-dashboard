from pathlib import Path
import re
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Nigerian Credit Risk | Portfolio Dashboard", page_icon="📊", layout="wide", initial_sidebar_state="expanded")
ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"
VISUALS = ROOT / "visuals"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0b1020; color: #edf2ff; }
[data-testid="stSidebar"] { background: #10182b; border-right: 1px solid #26334f; }
[data-testid="stHeader"] { background: rgba(11,16,32,0.92); }
h1, h2, h3 { font-family: 'Manrope', sans-serif; letter-spacing: -0.03em; }
.hero { padding: 1.5rem 1.7rem; border: 1px solid #263958; border-radius: 18px; background: linear-gradient(120deg,#142542 0%,#111a31 58%,#182a43 100%); margin-bottom: 1.2rem; }
.eyebrow { color: #76b7ff; text-transform: uppercase; letter-spacing: .16em; font-size: .72rem; font-weight: 700; }
.hero h1 { font-size: clamp(1.8rem,4vw,2.65rem); margin: .45rem 0 .35rem; color: #f4f7ff; }
.hero p { color: #bdcbe2; margin: 0; max-width: 850px; }
.metric-card { background: #131e33; border: 1px solid #263958; border-radius: 15px; padding: 1rem 1.1rem; min-height: 112px; }
.metric-label { color: #9eafca; font-size: .78rem; font-weight: 600; }
.metric-value { color: #f3f7ff; font-family: 'Manrope',sans-serif; font-size: 1.65rem; font-weight: 800; margin-top: .35rem; }
.metric-note { color: #8fa4c4; font-size: .72rem; margin-top: .15rem; }
.section-note { color: #a9bad3; font-size: .9rem; }
.info-panel { background: #121d31; border: 1px solid #293a57; border-radius: 14px; padding: 1rem 1.1rem; color: #c6d3e7; }
.status-pill { display: inline-block; border: 1px solid #8d6c36; color: #ffd68b; background: #332817; padding: .25rem .65rem; border-radius: 99px; font-size: .75rem; font-weight: 700; }
div[data-testid="stMetric"] { background: #131e33; border: 1px solid #263958; padding: 1rem; border-radius: 14px; }
div[data-testid="stMetricLabel"] { color: #9eafca; }
div[data-testid="stMetricValue"] { color: #f3f7ff; }
[data-testid="stCaptionContainer"] { color: #91a5c4 !important; }
hr { border-color: #263958; }
</style>
""", unsafe_allow_html=True)

def load_summary(filename):
    path = REPORTS / filename
    if not path.exists():
        st.error(f"Required aggregate file is missing: {path}")
        st.stop()
    return pd.read_csv(path)

def clean_number(value):
    text = str(value).strip().replace("₦", "").replace(",", "").replace("%", "")
    text = re.sub("[^0-9.-]", "", text)
    return float(text) if text else 0.0

def metric_value(frame, metric_column, value_column, metric_name):
    matches = frame.loc[frame[metric_column].astype(str).str.strip() == metric_name, value_column]
    if matches.empty:
        raise ValueError(f"Metric not found in summary: {metric_name}")
    return matches.iloc[0]

def money(value):
    return f"₦{value:,.2f}"

financial = load_summary("financial_kpi_summary.csv")
risk = load_summary("credit_risk_summary.csv")
financial.columns = ["Metric", "Value"]
risk.columns = ["Metric", "Value"]

total_records = int(clean_number(metric_value(financial, "Metric", "Value", "Total Current-Loan Records")))
principal = clean_number(metric_value(financial, "Metric", "Value", "Total Principal Disbursed"))
avg_principal = clean_number(metric_value(financial, "Metric", "Value", "Average Principal per Loan"))
median_principal = clean_number(metric_value(financial, "Metric", "Value", "Median Principal per Loan"))
expected_due = clean_number(metric_value(financial, "Metric", "Value", "Total Expected Amount Due"))
contractual_difference = clean_number(metric_value(financial, "Metric", "Value", "Expected Amount Due Less Principal"))
good_count = int(clean_number(metric_value(risk, "Metric", "Value", "Total Loans Labelled GOOD")))
bad_count = int(clean_number(metric_value(risk, "Metric", "Value", "Total Loans Labelled BAD")))
good_share = clean_number(metric_value(risk, "Metric", "Value", "GOOD Label Share (%)"))
bad_share = clean_number(metric_value(risk, "Metric", "Value", "BAD Label Share (%)"))

with st.sidebar:
    st.markdown("## 📊 Credit Risk Analytics")
    st.caption("Nigerian loan portfolio")
    page = st.radio("NAVIGATION", ["Overview", "Class-label analysis", "Financial snapshot", "Exploratory visuals", "Methodology & limitations"])
    st.divider()
    st.caption("Source: Data Science Nigeria Credit Risk Prediction dataset")
    st.caption("Portfolio analysis • Aggregate data only")

st.markdown("""
<div class="hero">
<div class="eyebrow">Financial analytics · Nigeria</div>
<h1>Nigerian Credit Risk & Loan Portfolio</h1>
<p>An interactive summary of loan portfolio composition, GOOD/BAD dataset labels and selected financial indicators. This dashboard uses aggregate project outputs only.</p>
</div>
""", unsafe_allow_html=True)

if page == "Overview":
    st.markdown("### Portfolio at a glance")
    st.markdown('<p class="section-note">A high-level view of the current-loan cohort and its supplied class labels.</p>', unsafe_allow_html=True)
    cols = st.columns(4)
    cards = [
        ("Current-loan records", f"{total_records:,}", "Records in the performance cohort"),
        ("Principal recorded", f"₦{principal:,.0f}", "Total principal across current-loan records"),
        ("GOOD label share", f"{good_share:.2f}%", f"{good_count:,} records"),
        ("BAD label share", f"{bad_share:.2f}%", f"{bad_count:,} records"),
    ]
    for col, (label, value, note) in zip(cols, cards):
        with col:
            st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)
    st.write("")
    left, right = st.columns([1.05, 1])
    with left:
        st.markdown("#### GOOD/BAD class-label mix")
        label_df = pd.DataFrame({"Dataset label": ["GOOD", "BAD"], "Records": [good_count, bad_count]})
        fig = px.pie(label_df, names="Dataset label", values="Records", hole=0.66, color="Dataset label", color_discrete_map={"GOOD": "#49c6a5", "BAD": "#f29b70"})
        fig.update_traces(textposition="outside", textinfo="label+percent", marker=dict(line=dict(color="#0b1020", width=3)))
        fig.update_layout(height=330, margin=dict(t=10,b=10,l=10,r=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#dce7f7", showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Financial snapshot")
        st.metric("Average principal per record", money(avg_principal))
        st.metric("Median principal per record", money(median_principal))
        st.metric("Total expected amount due", money(expected_due))
        st.metric("Expected amount due less principal", money(contractual_difference))
        st.caption("The final figure is a contractual amount difference, not realised interest, fees, revenue or profit.")
    st.markdown('<div class="info-panel"><strong>Interpretation:</strong> GOOD and BAD are the labels supplied in good_bad_flag. They are not presented here as verified repayment, default, delinquency or NPL outcomes.</div>', unsafe_allow_html=True)

elif page == "Class-label analysis":
    st.markdown("### Class-label analysis")
    st.markdown('<p class="section-note">Distribution and aggregate comparisons by the dataset-provided GOOD/BAD labels.</p>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.metric("GOOD-labelled records", f"{good_count:,}", f"{good_share:.2f}% of cohort")
    c2.metric("BAD-labelled records", f"{bad_count:,}", f"{bad_share:.2f}% of cohort")
    label_df = pd.DataFrame({"Dataset label": ["GOOD", "BAD"], "Records": [good_count, bad_count], "Share (%)": [good_share, bad_share]})
    fig = px.bar(label_df, x="Dataset label", y="Records", color="Dataset label", color_discrete_map={"GOOD": "#49c6a5", "BAD": "#f29b70"}, text="Records")
    fig.update_traces(texttemplate="%{text:,}", textposition="outside")
    fig.update_layout(height=380, showlegend=False, margin=dict(t=25,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#dce7f7", yaxis_title="Number of records")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(label_df, hide_index=True, use_container_width=True)
    st.info("These percentages describe the target labels in this dataset. Confirm the official target definition before interpreting them as a real-world credit outcome.")

elif page == "Financial snapshot":
    st.markdown("### Financial snapshot")
    st.markdown('<p class="section-note">Aggregate loan amount and expected contractual amount indicators.</p>', unsafe_allow_html=True)
    cols = st.columns(3)
    cols[0].metric("Total principal", money(principal))
    cols[1].metric("Average principal", money(avg_principal))
    cols[2].metric("Median principal", money(median_principal))
    cols = st.columns(2)
    cols[0].metric("Total expected amount due", money(expected_due))
    cols[1].metric("Expected amount due less principal", money(contractual_difference))
    st.dataframe(financial, hide_index=True, use_container_width=True)
    st.markdown('<div class="info-panel">The amount due less principal is calculated from the supplied loan fields. It should not be interpreted as collected interest, realised income, fees, revenue or profit.</div>', unsafe_allow_html=True)

elif page == "Exploratory visuals":
    st.markdown("### Exploratory visuals")
    st.markdown('<p class="section-note">Existing charts generated by the analysis notebook. They are descriptive views, not causal evidence.</p>', unsafe_allow_html=True)
    charts = [
        ("01_good_bad_distribution.png", "GOOD/BAD label distribution"),
        ("02_bad_rate_by_amount_tier.png", "BAD-label share by loan amount tier"),
        ("03_bad_rate_by_repayment_delay_tier.png", "BAD-label share by historical repayment-delay tier"),
    ]
    for filename, title in charts:
        image_path = VISUALS / filename
        st.markdown(f"#### {title}")
        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
        else:
            st.warning(f"Chart asset not found: {filename}")
    st.caption("Chart filenames retain the original analysis naming. BAD rate refers to BAD-label share unless the target definition is independently confirmed.")

else:
    st.markdown("### Methodology & limitations")
    st.markdown("""
**Data sources**
- Current-loan performance records (trainperf.csv)
- Borrower demographics (traindemographics.csv)
- Previous-loan history (trainprevloans.csv)

**Workflow**
1. Inspect schemas, missing values, duplicate records and customer-key coverage.
2. Investigate repeated demographic customer IDs.
3. Aggregate one-to-many previous-loan records to customer level.
4. Left-join supporting information to the current-loan cohort.
5. Calculate portfolio summaries and explore patterns associated with the class label.
6. Prepare candidate features and a preprocessing workflow.
""")
    st.markdown("#### Project status")
    st.markdown('<span class="status-pill">Predictive model evaluation pending</span>', unsafe_allow_html=True)
    st.write("The notebook contains feature preparation and preprocessing code. A completed classifier comparison and validated test-set evaluation are not yet documented.")
    st.markdown("#### Important limitations")
    st.markdown("""
- The operational definition of good_bad_flag has not been verified here.
- Missing or unmatched demographic/history records affect coverage.
- Missing previous-loan history does not prove that a borrower had no earlier borrowing.
- Historical associations do not establish causation or future repayment behaviour.
- This dashboard is descriptive; it is not a live underwriting tool or production credit-scoring system.
- No validated model metrics, recommended decision threshold or automated lending decision is presented.
""")
    st.markdown("#### Data privacy")
    st.success("This dashboard reads aggregate summary CSVs and chart images only. It does not load raw or customer-level datasets.")

st.divider()
st.caption("Nigerian Credit Risk & Loan Portfolio Analysis · Built with Streamlit · Aggregate project outputs only")
