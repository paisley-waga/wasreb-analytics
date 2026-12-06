import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(
    page_title="WASREB Kenya Water Utilities Dashboard",
    page_icon="💧",
    layout="wide"
)

# 2. Load the enriched Week 3 dataset
@st.cache_data
def load_data():
    return pd.read_csv("master_wasreb_18_clustered.csv")

df = load_data()

# 3. Header & Introduction
st.title("💧 Kenyan Water Utilities Performance & Nairobi NRW Simulator")
st.markdown(
    "Interactive benchmarking of **94 regulated Water Service Providers (WSPs)** across Kenya "
    "based on **WASREB Impact Report Issue No. 18 (FY 2024/25)**."
)

# 4. Sidebar Filters
st.sidebar.header("🔍 Filter Water Utilities")

size_options = sorted(df["Utility_Size"].dropna().unique().tolist())
selected_sizes = st.sidebar.multiselect(
    "Utility Size Tier",
    options=size_options,
    default=size_options
)

tier_options = sorted(df["Performance_Tier"].dropna().unique().tolist())
selected_tiers = st.sidebar.multiselect(
    "Machine Learning Cluster Tier",
    options=tier_options,
    default=tier_options
)

filtered_df = df[
    df["Utility_Size"].isin(selected_sizes) &
    df["Performance_Tier"].isin(selected_tiers)
].copy()

# 5. Top KPI Summary Cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Selected Utilities", f"{len(filtered_df)} / {len(df)}")
col2.metric(
    "Avg Non-Revenue Water",
    f"{filtered_df['NRW_Pct'].mean():.1f}%",
    delta=f"{filtered_df['NRW_Pct'].mean() - 20:.1f}% vs 20% target",
    delta_color="inverse"
)
col3.metric(
    "Avg O&M Cost Coverage",
    f"{filtered_df['OM_Cost_Coverage_Pct'].mean():.1f}%",
    delta=f"{filtered_df['OM_Cost_Coverage_Pct'].mean() - 100:.1f}% vs 100% break-even"
)
col4.metric(
    "Avg Water Coverage",
    f"{filtered_df['Water_Coverage_Pct'].mean():.1f}%"
)

st.divider()

# 6. Interactive Tabs: Sector Explorer vs. Nairobi Water Recovery Simulator
tab1, tab2 = st.tabs(["📊 National Benchmarking & Clusters", "🚰 Nairobi Water Deficit & NRW Simulator"])

with tab1:
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Non-Revenue Water vs. O&M Cost Coverage")
        fig_scatter = px.scatter(
            filtered_df,
            x="NRW_Pct",
            y="OM_Cost_Coverage_Pct",
            color="Performance_Tier",
            size="Total_Score",
            hover_name="Utility",
            hover_data={
                "Utility_Size": True,
                "Total_Score": True,
                "Water_Coverage_Pct": ":.1f",
                "Hours_Supply": ":.1f",
                "NRW_Pct": ":.1f",
                "OM_Cost_Coverage_Pct": ":.1f"
            },
            labels={
                "NRW_Pct": "Non-Revenue Water (%)",
                "OM_Cost_Coverage_Pct": "O&M Cost Coverage (%)",
                "Performance_Tier": "ML Tier"
            },
            color_discrete_map={
                "Tier 1: High-Performing Leaders": "#2ca02c",
                "Tier 2: Mid-Tier / Urban Transition": "#ff7f0e",
                "Tier 3: Vulnerable / Struggling": "#d62728"
            }
        )
        fig_scatter.add_hline(y=100, line_dash="dash", line_color="green", annotation_text="100% Cost Recovery")
        fig_scatter.add_vline(x=20, line_dash="dot", line_color="orange", annotation_text="20% NRW Target")
        st.plotly_chart(fig_scatter, use_container_width=True)

    with c2:
        st.subheader("Top 15 Utilities in Selection (by WASREB Total Score)")
        top_selection = filtered_df.sort_values("Total_Score", ascending=False).head(15)
        fig_bar = px.bar(
            top_selection.sort_values("Total_Score", ascending=True),
            x="Total_Score",
            y="Utility",
            color="Utility_Size",
            orientation="h",
            hover_data=["Overall_Rank", "NRW_Pct", "OM_Cost_Coverage_Pct"],
            labels={"Total_Score": "WASREB Total Score (Max 200)", "Utility": ""}
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("📋 Filtered Utility Data Table")
    display_cols = [
        "Utility", "Utility_Size", "Performance_Tier", "Overall_Rank",
        "Total_Score", "NRW_Pct", "OM_Cost_Coverage_Pct",
        "Water_Coverage_Pct", "Hours_Supply", "Collection_Efficiency_Pct"
    ]
    st.dataframe(
        filtered_df[display_cols].sort_values("Total_Score", ascending=False),
        use_container_width=True,
        hide_index=True
    )

with tab2:
    st.subheader("🚰 Nairobi Water Deficit & Non-Revenue Water (NRW) Recovery Simulator")
    st.markdown(
        "Nairobi City Water and Sewerage Company (NCWSC) serves **4.38M** of **5.57M** residents "
        "(leaving **~1.19M residents** unserved) while losing **54%** of produced water to leaks, bursts, and commercial losses."
    )

    nairobi_row = df[df["Utility"] == "Nairobi"].iloc[0]
    current_nrw = float(nairobi_row["NRW_Pct"])
    served_pop = float(nairobi_row["Total Served Population"])
    total_pop = float(nairobi_row["Total Service Area Population in"])

    target_nrw = st.slider(
        "Simulate Target Non-Revenue Water (%) for Nairobi (Current = 54% | WASREB Benchmark = 20% | Nyeri = 18%)",
        min_value=15,
        max_value=54,
        value=20,
        step=1
    )

    # Calculate recovered water share and equivalent additional residents reachable
    delivered_share_now = (100 - current_nrw) / 100.0
    delivered_share_new = (100 - target_nrw) / 100.0
    water_gain_multiplier = delivered_share_new / delivered_share_now
    potential_served_pop = min(total_pop, served_pop * water_gain_multiplier)
    extra_residents_reached = max(0, potential_served_pop - served_pop)
    nrw_reduction_pts = current_nrw - target_nrw

    s1, s2, s3 = st.columns(3)
    s1.metric("NRW Reduction", f"-{nrw_reduction_pts:.0f} percentage points", f"From 54% → {target_nrw}%")
    s2.metric("Effective Supply Gain", f"+{(water_gain_multiplier - 1)*100:.1f}% more billed water", "Without building a new dam")
    s3.metric("Additional Residents Reachable", f"+{extra_residents_reached:,.0f} people", f"Total reachable: {potential_served_pop:,.0f} / {total_pop:,.0f}")

    # Peer comparison bar chart for Nairobi vs Top Public Utilities
    peer_names = ["Nairobi", "Mombasa", "Eldoret", "Kisumu", "Nakuru Urban", "Nyeri"]
    peers_df = df[df["Utility"].isin(peer_names)].copy()
    fig_peers = px.bar(
        peers_df.sort_values("NRW_Pct", ascending=False),
        x="Utility",
        y=["NRW_Pct", "Water_Coverage_Pct", "OM_Cost_Coverage_Pct"],
        barmode="group",
        title="How Nairobi Compares Against Peer Kenyan Cities",
        labels={"value": "Percentage (%)", "variable": "Metric"}
    )
    fig_peers.add_hline(y=20, line_dash="dot", line_color="red", annotation_text="20% NRW Limit")
    st.plotly_chart(fig_peers, use_container_width=True)
