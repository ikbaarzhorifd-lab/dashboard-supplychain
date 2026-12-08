import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==============================================================================
# PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="AEGIS-LOGISTICS // US-Style Futuristic Supply Chain HUD",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# CUSTOM FUTURISTIC AMERICAN AEROSPACE / CYBER-COMMAND CSS
# ==============================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Orbitron:wght@500;700;900&family=Rajdhani:wght@400;500;600;700&display=swap');

/* Global Cyber Grid Background */
.stApp {
    background-color: #040812;
    background-image:
        radial-gradient(circle at 15% 15%, rgba(0, 240, 255, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 85% 20%, rgba(255, 42, 95, 0.07) 0%, transparent 40%),
        linear-gradient(rgba(0, 240, 255, 0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 240, 255, 0.03) 1px, transparent 1px);
    background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px;
    font-family: 'Rajdhani', sans-serif;
    color: #E2E8F0;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #070D1D 0%, #0B152E 100%);
    border-right: 1px solid rgba(0, 240, 255, 0.25);
    box-shadow: 4px 0 24px rgba(0, 0, 0, 0.6);
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 1.2px;
    color: #00F0FF !important;
    text-transform: uppercase;
    font-size: 0.95rem !important;
}

/* Top Command Center Hero Banner */
.hud-banner {
    position: relative;
    background: linear-gradient(135deg, rgba(10, 20, 45, 0.92) 0%, rgba(6, 12, 28, 0.96) 100%);
    border: 1px solid rgba(0, 240, 255, 0.38);
    border-left: 5px solid #00F0FF;
    border-right: 5px solid #FF2A5F;
    border-radius: 6px;
    padding: 20px 26px;
    margin-bottom: 22px;
    box-shadow: 0 0 28px rgba(0, 240, 255, 0.12), inset 0 0 20px rgba(0, 240, 255, 0.04);
}

.hud-topbar {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    color: #00F0FF;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
    text-transform: uppercase;
}

.status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    background-color: #00FF9D;
    border-radius: 50%;
    margin-right: 6px;
    box-shadow: 0 0 8px #00FF9D;
}

.hud-title {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 1.75rem;
    letter-spacing: 2px;
    background: linear-gradient(90deg, #FFFFFF 0%, #00F0FF 55%, #3B82F6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    text-transform: uppercase;
}

.hud-subtitle {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.05rem;
    color: #94A3B8;
    margin-top: 6px;
    letter-spacing: 0.6px;
}

/* Futuristic KPI Telemetry Cards */
.kpi-card {
    position: relative;
    background: linear-gradient(160deg, rgba(13, 24, 52, 0.85) 0%, rgba(7, 13, 30, 0.92) 100%);
    border: 1px solid rgba(0, 240, 255, 0.28);
    border-radius: 6px;
    padding: 16px 18px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.45), inset 0 0 12px rgba(0, 240, 255, 0.04);
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    overflow: hidden;
}

.kpi-card:hover {
    transform: translateY(-2px);
    border-color: #00F0FF;
    box-shadow: 0 0 22px rgba(0, 240, 255, 0.22);
}

.kpi-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, #00F0FF, #3B82F6, #FF2A5F);
}

.kpi-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.70rem;
    color: #64748B;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}

.kpi-label {
    font-family: 'Rajdhani', sans-serif;
    font-weight: 700;
    font-size: 0.95rem;
    color: #CBD5E1;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 2px;
}

.kpi-value {
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    font-size: 1.65rem;
    color: #00F0FF;
    text-shadow: 0 0 12px rgba(0, 240, 255, 0.45);
    margin: 6px 0 4px 0;
}

.kpi-value-alert {
    color: #FF2A5F;
    text-shadow: 0 0 12px rgba(255, 42, 95, 0.45);
}

.kpi-value-emerald {
    color: #00FF9D;
    text-shadow: 0 0 12px rgba(0, 255, 157, 0.35);
}

.kpi-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #94A3B8;
}

/* Section Headers */
.section-hud {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #F8FAFC;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    padding: 8px 14px;
    margin: 14px 0 12px 0;
    background: linear-gradient(90deg, rgba(0, 240, 255, 0.14) 0%, transparent 100%);
    border-left: 3px solid #00F0FF;
}

/* Simulation Tactical Output Box */
.sim-readout {
    background: rgba(6, 15, 35, 0.95);
    border: 1px solid #00F0FF;
    border-left: 4px solid #FF2A5F;
    border-radius: 5px;
    padding: 12px 14px;
    margin-top: 10px;
    font-family: 'Rajdhani', sans-serif;
    box-shadow: 0 0 15px rgba(0, 240, 255, 0.18);
}

.sim-readout-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #00F0FF;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 4px;
}

.sim-readout-body {
    font-size: 0.98rem;
    font-weight: 600;
    color: #FFFFFF;
}

/* Buttons */
.stButton > button, .stDownloadButton > button {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.78rem !important;
    letter-spacing: 1.2px !important;
    text-transform: uppercase !important;
    background: linear-gradient(90deg, rgba(0, 240, 255, 0.15), rgba(59, 130, 246, 0.25)) !important;
    color: #00F0FF !important;
    border: 1px solid #00F0FF !important;
    border-radius: 4px !important;
    box-shadow: 0 0 12px rgba(0, 240, 255, 0.2) !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    background: #00F0FF !important;
    color: #040812 !important;
    box-shadow: 0 0 20px rgba(0, 240, 255, 0.65) !important;
}

/* Divider line */
hr {
    border-color: rgba(0, 240, 255, 0.2) !important;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# DATA LOADING
# ==============================================================================
@st.cache_data
def load_data():
    return pd.read_csv("data/processed/hasil_prediksi_preskriptif.csv")

df = load_data()

# ==============================================================================
# TOP FUTURISTIC COMMAND BANNER
# ==============================================================================
st.markdown("""
<div class="hud-banner">
    <div class="hud-topbar">
        <div><span class="status-dot"></span>SYSTEM ONLINE // SPARK MLLIB RANDOM FOREST ENGINE</div>
        <div>UNIT: PRODI TI - KELAS 7A // UIN SALATIGA</div>
    </div>
    <div class="hud-title">AEGIS-7A // GLOBAL SUPPLY CHAIN COMMAND HUD</div>
    <div class="hud-subtitle">
        Autonomous Predictive Risk Telemetry &amp; Prescriptive Logistics Dispatch System &bull; Dataset: DataCo Smart Supply Chain (180.5K Records)
    </div>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# SIDEBAR: TACTICAL FILTERS & PRESCRIPTIVE SIMULATOR
# ==============================================================================
st.sidebar.markdown("### // TACTICAL TELEMETRY FILTERS")

region_options = sorted(df["Order Region"].unique())
selected_regions = st.sidebar.multiselect(
    "SECTOR / ORDER REGION:",
    options=region_options,
    default=region_options[:6]
)

ship_options = sorted(df["Shipping Mode"].unique())
selected_ships = st.sidebar.multiselect(
    "TRANSIT CLASS / SHIPPING MODE:",
    options=ship_options,
    default=ship_options
)

aksi_options = sorted(df["Rekomendasi_Preskriptif"].unique())
selected_aksi = st.sidebar.multiselect(
    "PRESCRIPTIVE PROTOCOL:",
    options=aksi_options,
    default=aksi_options
)

min_prob = st.sidebar.slider(
    "MIN DELAY RISK THRESHOLD:",
    min_value=0.0,
    max_value=1.0,
    value=0.0,
    step=0.05
)

df_filtered = df[
    (df["Order Region"].isin(selected_regions)) &
    (df["Shipping Mode"].isin(selected_ships)) &
    (df["Rekomendasi_Preskriptif"].isin(selected_aksi)) &
    (df["prob_terlambat"] >= min_prob)
]

# ==============================================================================
# FUTURISTIC KPI TELEMETRY CARDS
# ==============================================================================
total_orders = len(df_filtered)
avg_risk = (df_filtered["prob_terlambat"].mean() * 100) if total_orders > 0 else 0.0
total_sales = df_filtered["Sales"].sum()
total_profit = df_filtered["Order Profit Per Order"].sum()
high_risk_count = len(df_filtered[df_filtered["prob_terlambat"] >= 0.75])

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-tag">[NODE-01 // VOLUME]</div>
        <div class="kpi-label">Active Shipments Tracked</div>
        <div class="kpi-value">{total_orders:,}</div>
        <div class="kpi-sub">FILTERED TELEMETRY RECORDS</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    risk_class = "kpi-value kpi-value-alert" if avg_risk >= 55 else "kpi-value"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-tag">[NODE-02 // RISK INDEX]</div>
        <div class="kpi-label">Mean Delay Probability</div>
        <div class="{risk_class}">{avg_risk:.1f}%</div>
        <div class="kpi-sub">CRITICAL (&ge;75%): {high_risk_count:,} ORDERS</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-tag">[NODE-03 // GROSS VALUE]</div>
        <div class="kpi-label">Total Cargo Valuation</div>
        <div class="kpi-value">${total_sales:,.0f}</div>
        <div class="kpi-sub">USD TRANSACTION VOLUME</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-tag">[NODE-04 // NET YIELD]</div>
        <div class="kpi-label">Projected Net Profit</div>
        <div class="kpi-value kpi-value-emerald">${total_profit:,.0f}</div>
        <div class="kpi-sub">CUMULATIVE ORDER MARGIN</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==============================================================================
# INTERACTIVE FUTURISTIC PLOTLY VISUALIZATIONS
# ==============================================================================
if total_orders == 0:
    st.warning("⚠️ NO TELEMETRY SIGNALS MATCH CURRENT FILTER PARAMETERS. ADJUST SIDEBAR CONTROLS.")
else:
    st.markdown('<div class="section-hud">// VISUAL TELEMETRY &amp; PREDICTIVE ANALYTICS</div>', unsafe_allow_html=True)
    col_left, col_right = st.columns(2)

    color_map_aksi = {
        "Prioritas VIP: Eskalasi Kurir Ekspres + Voucher Kompensasi 10%": "#FF2A5F",
        "Risiko Tinggi: Kirim Notifikasi Penyesuaian SLA & Alihkan Mitra Logistik": "#FF9E00",
        "Risiko Sedang: Pantau Status Transit Secara Berkala": "#00F0FF",
        "Risiko Rendah: Proses Pengiriman Standar": "#00FF9D"
    }

    with col_left:
        aksi_counts = df_filtered["Rekomendasi_Preskriptif"].value_counts().reset_index()
        aksi_counts.columns = ["Rekomendasi_Preskriptif", "Jumlah_Order"]
        fig1 = px.bar(
            aksi_counts,
            x="Jumlah_Order",
            y="Rekomendasi_Preskriptif",
            orientation="h",
            color="Rekomendasi_Preskriptif",
            color_discrete_map=color_map_aksi,
            title="PRESCRIPTIVE DISPATCH PROTOCOL DISTRIBUTION",
            labels={"Jumlah_Order": "Order Volume", "Rekomendasi_Preskriptif": "Automated Protocol"}
        )
        fig1.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(10, 17, 36, 0.72)",
            plot_bgcolor="rgba(4, 8, 18, 0.65)",
            font=dict(family="Rajdhani, sans-serif", color="#E2E8F0", size=13),
            title_font=dict(family="Orbitron, sans-serif", color="#00F0FF", size=13),
            showlegend=False,
            height=410,
            margin=dict(l=15, r=20, t=50, b=35),
            xaxis=dict(gridcolor="rgba(0, 240, 255, 0.1)"),
            yaxis=dict(gridcolor="rgba(0, 240, 255, 0.1)")
        )
        st.plotly_chart(fig1, use_container_width=True)

    with col_right:
        region_risk = df_filtered.groupby(["Order Region", "Shipping Mode"], as_index=False)["prob_terlambat"].mean()
        fig2 = px.bar(
            region_risk,
            x="Order Region",
            y="prob_terlambat",
            color="Shipping Mode",
            barmode="group",
            color_discrete_sequence=["#FF2A5F", "#00F0FF", "#3B82F6", "#00FF9D"],
            title="DELAY PROBABILITY BY GLOBAL SECTOR & TRANSIT CLASS",
            labels={"prob_terlambat": "Delay Probability", "Order Region": "Global Region"}
        )
        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(10, 17, 36, 0.72)",
            plot_bgcolor="rgba(4, 8, 18, 0.65)",
            font=dict(family="Rajdhani, sans-serif", color="#E2E8F0", size=13),
            title_font=dict(family="Orbitron, sans-serif", color="#00F0FF", size=13),
            height=410,
            margin=dict(l=15, r=20, t=50, b=35),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            xaxis=dict(gridcolor="rgba(0, 240, 255, 0.1)"),
            yaxis=dict(gridcolor="rgba(0, 240, 255, 0.1)")
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Radar/Quadrant Bubble Chart
    cat_summary = df_filtered.groupby("Category Name", as_index=False).agg(
        Total_Order=("Order Id", "count"),
        Rata2_Risiko=("prob_terlambat", "mean"),
        Total_Profit=("Order Profit Per Order", "sum")
    ).sort_values("Total_Order", ascending=False).head(12)

    fig3 = px.scatter(
        cat_summary,
        x="Rata2_Risiko",
        y="Total_Profit",
        size="Total_Order",
        color="Category Name",
        hover_name="Category Name",
        color_discrete_sequence=px.colors.qualitative.Bold,
        title="RISK VS. PROFIT QUADRANT MATRIX (TOP 12 CARGO CATEGORIES)",
        labels={
            "Rata2_Risiko": "Mean Delay Probability",
            "Total_Profit": "Cumulative Profit ($ USD)",
            "Total_Order": "Shipment Count"
        }
    )
    fig3.update_traces(marker=dict(line=dict(width=1.5, color="#00F0FF"), opacity=0.88))
    fig3.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(10, 17, 36, 0.72)",
        plot_bgcolor="rgba(4, 8, 18, 0.65)",
        font=dict(family="Rajdhani, sans-serif", color="#E2E8F0", size=13),
        title_font=dict(family="Orbitron, sans-serif", color="#00F0FF", size=13),
        height=400,
        margin=dict(l=20, r=20, t=50, b=35),
        xaxis=dict(gridcolor="rgba(0, 240, 255, 0.12)"),
        yaxis=dict(gridcolor="rgba(0, 240, 255, 0.12)")
    )
    st.plotly_chart(fig3, use_container_width=True)

# ==============================================================================
# TACTICAL DATA GRID (PREDICTION & PRESCRIPTIVE ACTION LOG)
# ==============================================================================
st.markdown('<div class="section-hud">// LIVE SHIPMENT PREDICTION &amp; PRESCRIPTIVE ACTION LOG</div>', unsafe_allow_html=True)

search_query = st.text_input(
    "SEARCH TELEMETRY LOG (ORDER ID / CATEGORY / REGION):",
    placeholder="Type Order ID, Category Name, or Region..."
)

if search_query:
    df_table = df_filtered[
        df_filtered["Order Id"].astype(str).str.contains(search_query, case=False) |
        df_filtered["Category Name"].str.contains(search_query, case=False) |
        df_filtered["Order Region"].str.contains(search_query, case=False)
    ]
else:
    df_table = df_filtered

st.dataframe(
    df_table,
    use_container_width=True,
    height=360,
    column_config={
        "Order Id": st.column_config.NumberColumn("ORDER ID", format="%d"),
        "prob_terlambat": st.column_config.ProgressColumn(
            "DELAY RISK SCORE",
            help="Predicted late delivery probability from PySpark Random Forest",
            format="%.2f",
            min_value=0.0,
            max_value=1.0
        ),
        "Sales": st.column_config.NumberColumn("SALES ($)", format="$%.2f"),
        "Order Profit Per Order": st.column_config.NumberColumn("PROFIT ($)", format="$%.2f"),
        "Rekomendasi_Preskriptif": st.column_config.TextColumn("PRESCRIPTIVE ACTION PROTOCOL", width="large")
    }
)

csv_download = df_table.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇ EXPORT FILTERED TELEMETRY (CSV)",
    data=csv_download,
    file_name="aegis_supplychain_telemetry.csv",
    mime="text/csv"
)

# ==============================================================================
# SIDEBAR: REAL-TIME PRESCRIPTIVE RULE SIMULATOR
# ==============================================================================
st.sidebar.divider()
st.sidebar.markdown("### // PRESCRIPTIVE RULE SIMULATOR")

sim_ship = st.sidebar.selectbox(
    "SIMULATED TRANSIT CLASS:",
    ["First Class", "Second Class", "Same Day", "Standard Class"]
)
sim_prob = st.sidebar.slider(
    "SIMULATED DELAY PROBABILITY:",
    0.0, 1.0, 0.82, 0.01
)
sim_profit = st.sidebar.number_input(
    "ESTIMATED ORDER PROFIT ($):",
    min_value=-500.0, max_value=2000.0, value=65.0
)

if st.sidebar.button("EXECUTE DECISION ENGINE"):
    if sim_prob >= 0.75 and sim_profit >= 50:
        decision = "Prioritas VIP: Eskalasi Kurir Ekspres + Voucher Kompensasi 10%"
        level = "LEVEL-1 CRITICAL VIP"
    elif sim_prob >= 0.75:
        decision = "Risiko Tinggi: Kirim Notifikasi Penyesuaian SLA & Alihkan Mitra Logistik"
        level = "LEVEL-2 HIGH ALERT"
    elif sim_prob >= 0.45:
        decision = "Risiko Sedang: Pantau Status Transit Secara Berkala"
        level = "LEVEL-3 ELEVATED WATCH"
    else:
        decision = "Risiko Rendah: Proses Pengiriman Standar"
        level = "LEVEL-4 NOMINAL"

    st.sidebar.markdown(f"""
    <div class="sim-readout">
        <div class="sim-readout-title">{level} // {sim_ship.upper()}</div>
        <div class="sim-readout-body">{decision}</div>
    </div>
    """, unsafe_allow_html=True)

# ==============================================================================
# FOOTER & SYSTEM SPECIFICATION
# ==============================================================================
st.divider()
with st.expander("🛰️ SYSTEM ARCHITECTURE, DATA SOURCE & PRESCRIPTIVE LOGIC"):
    st.markdown("""
    - **Primary Dataset Source:** [DataCo Smart Supply Chain for Big Data Analysis — Kaggle](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis) (180,519 transactions, 53 attributes).
    - **Predictive Core:** PySpark MLlib `RandomForestClassifier` trained on pre-shipment features (zero data leakage, AUC-ROC: `0.7320`).
    - **Automated Prescriptive Decision Matrix:**
      1. `Delay Probability >= 0.75` AND `Order Profit >= $50` → **Prioritas VIP: Eskalasi Kurir Ekspres + Voucher Kompensasi 10%**
      2. `Delay Probability >= 0.75` AND `Order Profit < $50` → **Risiko Tinggi: Kirim Notifikasi Penyesuaian SLA & Alihkan Mitra Logistik**
      3. `0.45 <= Delay Probability < 0.75` → **Risiko Sedang: Pantau Status Transit Secara Berkala**
      4. `Delay Probability < 0.45` → **Risiko Rendah: Proses Pengiriman Standar**
    """)
