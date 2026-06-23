import streamlit as st
import pandas as pd
import numpy as np
import pickle
import html 

# ============================================================
# Page Configuration
# ============================================================
st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# Custom CSS — Clean, Professional Student-Project Styling
# ============================================================
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main background */
    .stApp {
        background-color: #f8f9fc;
    }

    /* Hero banner */
    .hero-banner {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,0,0,0.15);
    }
    .hero-banner h1 {
        color: #ffffff;
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }
    .hero-banner p {
        color: #a8b2d8;
        font-size: 1rem;
        margin: 0;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        color: #e2e8f0;
        padding: 0.3rem 0.9rem;
        border-radius: 20px;
        font-size: 0.78rem;
        margin-top: 0.8rem;
        letter-spacing: 0.5px;
    }

    /* Section cards */
    .section-card {
        background: #ffffff;
        border-radius: 14px;
        padding: 1.8rem;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07);
        border: 1px solid #e8ecf0;
        height: 100%;
    }
    .section-title {
        font-size: 1.15rem;
        font-weight: 600;
        color: #1a202c;
        margin-bottom: 0.3rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .section-subtitle {
        font-size: 0.83rem;
        color: #718096;
        margin-bottom: 1.4rem;
    }

    /* Result cards */
    .result-card {
        background: #f0f9ff;
        border: 1px solid #bae6fd;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-top: 1rem;
    }
    .result-title {
        font-size: 0.78rem;
        font-weight: 600;
        color: #0369a1;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 0.6rem;
    }
    .rec-item {
        display: flex;
        align-items: center;
        padding: 0.45rem 0;
        border-bottom: 1px solid #e0f2fe;
        font-size: 0.88rem;
        color: #1e3a5f;
    }
    .rec-item:last-child { border-bottom: none; }
    .rec-rank {
        background: #0ea5e9;
        color: white;
        border-radius: 50%;
        width: 22px;
        height: 22px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.72rem;
        font-weight: 700;
        margin-right: 0.7rem;
        flex-shrink: 0;
    }
    .sim-score {
        margin-left: auto;
        font-size: 0.75rem;
        color: #64748b;
        background: #e0f2fe;
        padding: 0.15rem 0.5rem;
        border-radius: 10px;
    }

    /* Segment result */
    .segment-result {
        border-radius: 12px;
        padding: 1.2rem 1.4rem;
        margin-top: 1rem;
        text-align: center;
    }
    .seg-high    { background: #fefce8; border: 1.5px solid #fbbf24; }
    .seg-regular { background: #eff6ff; border: 1.5px solid #60a5fa; }
    .seg-occ     { background: #f0fdf4; border: 1.5px solid #4ade80; }
    .seg-risk    { background: #fff1f2; border: 1.5px solid #fb7185; }

    .seg-name {
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    .seg-desc {
        font-size: 0.83rem;
        color: #475569;
        line-height: 1.5;
    }
    .seg-action {
        margin-top: 0.7rem;
        font-size: 0.78rem;
        font-weight: 600;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    .action-high { background: #fef08a; color: #854d0e; }
    .action-reg  { background: #bfdbfe; color: #1e40af; }
    .action-occ  { background: #bbf7d0; color: #14532d; }
    .action-risk { background: #fecdd3; color: #9f1239; }

    /* Metric pills */
    .metric-row {
        display: flex;
        gap: 0.8rem;
        margin-bottom: 1.2rem;
        flex-wrap: wrap;
    }
    .metric-pill {
        background: #f1f5f9;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 0.5rem 0.9rem;
        font-size: 0.8rem;
        color: #475569;
        flex: 1;
        text-align: center;
        min-width: 80px;
    }
    .metric-pill strong {
        display: block;
        font-size: 1.1rem;
        color: #1a202c;
        font-weight: 600;
    }

    /* Sidebar */
    .sidebar-info {
        background: #f8fafc;
        border-radius: 10px;
        padding: 1rem;
        font-size: 0.82rem;
        color: #475569;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
    }
    .sidebar-info h4 {
        color: #1a202c;
        font-size: 0.88rem;
        margin-bottom: 0.5rem;
    }

    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Button override */
    .stButton > button {
        background: linear-gradient(135deg, #0f3460, #0ea5e9);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.55rem 1.4rem;
        font-weight: 600;
        font-size: 0.88rem;
        width: 100%;
        transition: opacity 0.2s;
        letter-spacing: 0.3px;
    }
    .stButton > button:hover {
        opacity: 0.9;
        color: white;
        border: none;
    }

    /* Input labels */
    label { font-size: 0.85rem !important; font-weight: 500 !important; color: #374151 !important; }

    /* Divider */
    hr { border: none; border-top: 1px solid #e8ecf0; margin: 1.5rem 0; }

    /* Footer */
    .footer-bar {
        text-align: center;
        padding: 1rem;
        font-size: 0.78rem;
        color: #94a3b8;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# Load Saved Models
# ============================================================
@st.cache_resource
def load_models():
    with open('kmeans_model.pkl', 'rb') as f:
        kmeans = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('label_map.pkl', 'rb') as f:
        label_map = pickle.load(f)
    sim_df = pd.read_csv('item_similarity.csv', index_col=0)
    return kmeans, scaler, label_map, sim_df

try:
    kmeans, scaler, label_map, sim_df = load_models()
    models_loaded = True
except FileNotFoundError:
    models_loaded = False


# ============================================================
# Sidebar
# ============================================================
with st.sidebar:
    st.markdown("## 🛒 Shopper Spectrum")
    st.markdown("---")

    st.markdown("""
    <div class="sidebar-info">
        <h4>📌 About This Project</h4>
        An end-to-end ML project built on the UCI Online Retail Dataset.
        Uses <b>RFM Analysis + KMeans Clustering</b> for customer segmentation
        and <b>Item-Based Collaborative Filtering</b> for product recommendations.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-info">
        <h4>🧰 Tech Stack</h4>
        Python · Pandas · Scikit-learn<br>
        Matplotlib · Seaborn · Streamlit
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-info">
        <h4>📊 Dataset</h4>
        Source: UCI Machine Learning Repository<br>
        Sample used: <b>50,000 transactions</b><br>
        Customers segmented: varies by run
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-info">
        <h4>🔵 Segment Guide</h4>
        🟡 <b>High-Value</b> — Top spenders, frequent buyers<br>
        🔵 <b>Regular</b> — Steady, mid-range customers<br>
        🟢 <b>Occasional</b> — Low frequency purchasers<br>
        🔴 <b>At-Risk</b> — Inactive, needs win-back
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='font-size:0.75rem;color:#94a3b8;text-align:center;margin-top:1rem;'>Built as part of ML Internship Project</div>", unsafe_allow_html=True)


# ============================================================
# Hero Banner
# ============================================================
st.markdown("""
<div class="hero-banner">
    <h1>🛒 Shopper Spectrum</h1>
    <p>Customer Segmentation & Product Recommendation Engine</p>
    <span class="hero-badge">📦 Online Retail Analytics · KMeans · Collaborative Filtering</span>
</div>
""", unsafe_allow_html=True)


# ============================================================
# Model not loaded warning
# ============================================================
if not models_loaded:
    st.error("⚠️ Model files not found. Please run the Jupyter notebook first to generate `kmeans_model.pkl`, `scaler.pkl`, `label_map.pkl`, and `item_similarity.csv`.")
    st.stop()


# ============================================================
# Quick Stats Row
# ============================================================
total_products = len(sim_df.columns)
total_segments = len(label_map)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("📦 Products in Index", f"{total_products:,}")
with c2:
    st.metric("🧩 Customer Segments", total_segments)
with c3:
    st.metric("🔗 Algorithm", "Cosine Similarity")
with c4:
    st.metric("🤖 Clustering", "KMeans (K=4)")

st.markdown("<hr>", unsafe_allow_html=True)


# ============================================================
# Two Column Layout
# ============================================================
col1, col2 = st.columns(2, gap="large")


# ---- MODULE 1: Product Recommendation ----
with col1:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">🎯 Product Recommendation</div>
        <div class="section-subtitle">Enter any keyword to find the 5 most similar products based on purchase patterns.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    product_input = st.text_input(
        "Product keyword",
        placeholder="Try: HEART, LANTERN, BAG, CLOCK, CANDLE",
        label_visibility="collapsed"
    )
    st.caption("💡 Tip: Enter a partial name. e.g. typing 'HEART' will match all heart-related products.")

    rec_btn = st.button("🔍 Find Similar Products", key="rec_btn")

    if rec_btn:
        if product_input.strip() == "":
            st.warning("Please enter a product keyword.")
        else:
            matches = [c for c in sim_df.columns if product_input.upper() in c.upper()]
            if not matches:
                st.error(f"No product found matching **'{product_input}'**. Try a different keyword.")
            else:
                matched = matches[0]
                scores = sim_df[matched].drop(matched).sort_values(ascending=False).head(5)

                items_html = ""

                for i, (prod, score) in enumerate(scores.items(), 1):
                   prod = html.escape(str(prod))
                   bar_w = int(score * 100)

                   items_html += f"""
                   <div class="rec-row">
                    <div class="rec-num">{i}</div>
                    <div class="rec-name">{prod}</div>
                    <div class="rec-bar-bg">
                    <div class="rec-bar-fill" style="width:{bar_w}%"></div>
                </div>
                <div class="rec-score">{score:.3f}</div>
                </div>
                """

                st.markdown(f"""
                <div class="result-card">
                    <div class="result-title">✅ Matched: {matched}</div>
                    {items_html}
                </div>
                """, unsafe_allow_html=True)


# ---- MODULE 2: Customer Segmentation ----
with col2:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">🧠 Customer Segmentation</div>
        <div class="section-subtitle">Enter a customer's RFM values to instantly predict their segment.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    recency   = st.slider("📅 Recency — Days since last purchase", 0, 500, 30)
    frequency = st.slider("🔁 Frequency — Number of orders placed", 1, 200, 5)
    monetary  = st.slider("💰 Monetary — Total spend (£)", 0, 10000, 200)

    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-pill"><strong>{recency}</strong> Days ago</div>
        <div class="metric-pill"><strong>{frequency}</strong> Orders</div>
        <div class="metric-pill"><strong>£{monetary}</strong> Spent</div>
    </div>
    """, unsafe_allow_html=True)

    seg_btn = st.button("🧩 Predict My Segment", key="seg_btn")

    if seg_btn:
        rfm_input = np.array([[np.log1p(recency), np.log1p(frequency), np.log1p(monetary)]])
        rfm_scaled_input = scaler.transform(rfm_input)
        cluster = kmeans.predict(rfm_scaled_input)[0]
        segment = label_map.get(cluster, 'Unknown')

        config = {
            'High-Value': {
                'emoji': '🟡', 'card_class': 'seg-high', 'action_class': 'action-high',
                'desc': 'This customer purchases frequently, spends generously, and bought very recently. They are your most valuable asset.',
                'action': '⭐ Enroll in VIP Loyalty Program'
            },
            'Regular': {
                'emoji': '🔵', 'card_class': 'seg-regular', 'action_class': 'action-reg',
                'desc': 'A reliable, steady buyer with moderate spending. Consistent engagement keeps them in this segment.',
                'action': '📣 Target with Cross-Sell Campaigns'
            },
            'Occasional': {
                'emoji': '🟢', 'card_class': 'seg-occ', 'action_class': 'action-occ',
                'desc': 'Purchases infrequently and spends less. Has potential to be moved up with the right incentives.',
                'action': '🎁 Send Discount / Bundle Offers'
            },
            'At-Risk': {
                'emoji': '🔴', 'card_class': 'seg-risk', 'action_class': 'action-risk',
                'desc': 'Has not purchased in a long time and shows low engagement. Immediate action is needed to re-engage.',
                'action': '🚨 Launch Win-Back Email Campaign'
            }
        }

        c = config.get(segment, config['Occasional'])

        st.markdown(f"""
        <div class="segment-result {c['card_class']}">
            <div class="seg-name">{c['emoji']} {segment} Customer</div>
            <div class="seg-desc">{c['desc']}</div>
            <span class="seg-action {c['action_class']}">{c['action']}</span>
        </div>
        """, unsafe_allow_html=True)


# ============================================================
# Footer
# ============================================================


st.markdown("""
<div class="footer-bar">
    🛒 Shopper Spectrum &nbsp;|&nbsp; Built with Python & Streamlit &nbsp;|&nbsp; Online Retail ML Project
</div>
""", unsafe_allow_html=True)

