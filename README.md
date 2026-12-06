💧 Kenyan Water Utilities Performance Analysis (WASREB Impact Report 18)

🚀 Live Interactive Dashboard & Nairobi NRW Simulator: Launch App
An end-to-end data extraction, cleaning, machine learning, and interactive visualization pipeline benchmarking 94 regulated Water Service Providers (WSPs) across Kenya using data from the Water Services Regulatory Board (WASREB) Impact Report Issue No. 18 (FY 2024/25).

🎯 Project Objectives

• Automate PDF Data Extraction: Parse multi-column and vertically rotated tables from official WASREB regulatory reports into structured, analysis-ready datasets.
• Entity Resolution & Cleaning: Standardize utility names, decode custom PDF font encodings, categorize providers by size (Very Large, Large, Medium, Small, Private), and merge general operational data with the 9 ranked Key Performance Indicators (KPIs).
• Sector Benchmarking & Machine Learning: Segment utilities into operational peer tiers using K-Means clustering and model the primary drivers of Operation & Maintenance (O&M) cost coverage.
• Civic Data Storytelling: Provide an interactive Nairobi Water Deficit & Non-Revenue Water (NRW) Simulator showing how reducing water losses can expand water access without new dam construction.

🔍 Key Findings (Week 2 Exploratory Data Analysis)


1. The Private vs. Public Performance Divide

• Private utilities (Tatu City, Kiamumbi, Runda) outperform every public tier, averaging 13.7% Non-Revenue Water (NRW) (beating WASREB's ≤20% sector benchmark) and 108.0% O&M Cost Coverage, with all three finishing inside the national Top 6.
• Public utility tiers average between 35.9% (Small) and 49.6% (Medium) water loss, while Medium (66.8%) and Small (67.0%) utilities fall roughly 33% short of covering day-to-day operating costs.

2. Urban Giants Lag Behind Mid-Sized Leaders

• Despite serving Kenya's largest populations, Nairobi ranks 34th (Total Score: 104, 54% NRW) and Mombasa ranks 59th (Total Score: 75, 61% NRW).
• Meanwhile, Nakuru Urban (171, Rank 1 public), Nyeri (170, Rank 2 public, 18% NRW), and Kisumu (158, Rank 5) show that large public utilities can achieve top-tier operational efficiency.

3. What Actually Drives Financial Survival (O&M Cost Coverage)?

• Correlation analysis reveals that Water Coverage (+0.67), Staff Productivity (-0.63 — fewer staff per 1,000 connections), Hours of Supply (+0.52), and Revenue Collection Efficiency (+0.45) are far stronger predictors of breaking even than NRW alone (-0.19).

🤖 Machine Learning & Clustering Insights (Week 3)


4. Segmenting Kenya's 94 Utilities into 3 Performance Tiers (K-Means, k=3)

• Using standardized KPIs and Principal Component Analysis (PCA), utilities naturally separate into Tier 1 (High-Performing Leaders), Tier 2 (Mid-Tier / Urban Transition), and Tier 3 (Vulnerable / Struggling).
• Nairobi and Mombasa fall into Tier 2, sitting just outside Tier 1 due to high water losses (54%–61% NRW) and coverage gaps.

5. Regression Drivers of O&M Cost Coverage

• Multiple linear regression quantifies the standardized impact of operational levers on financial break-even: Water Coverage (+9.9), Hours of Supply (+4.9), and Collection Efficiency (+3.3) strongly boost O&M cost coverage, whereas high Staff-to-Connection ratios (-9.7) reduce financial sustainability.

📂 Repository Structure


File	Description
01_extract_data.ipynb
	Python ETL notebook extracting, cleaning, and merging Tables 3.2 and 3.4 from Impact Report 18.
02_eda_analysis.ipynb
	Exploratory Data Analysis notebook investigating KPI correlations, urban rankings, and financial sustainability.
03_modeling_clustering.ipynb
	Machine Learning notebook applying K-Means clustering (k=3), PCA projection, and linear regression.
app.py
	Interactive Streamlit & Plotly web dashboard featuring national filters and the Nairobi NRW Simulator.
requirements.txt
	Python dependencies for Streamlit Community Cloud deployment.
master_wasreb_18.csv
	Unified 94-utility master dataset combining general metrics and KPI benchmarks.
master_wasreb_18_clustered.csv
	Enriched master dataset including K-Means cluster assignments and PCA coordinates.


🛠️ Tools & Workflow

• Language & Libraries: Python (pandas, pdfplumber, matplotlib, seaborn, scikit-learn, streamlit, plotly)
• Environment: VS Code, Jupyter Notebooks, Git/GitHub on Fedora Linux, Streamlit Community Cloud
• Development Workflow: Built using AI-assisted pair programming for rapid PDF parsing diagnostics, modeling, and dashboard deployment.

🚀 Roadmap

• [x] Week 1: PDF table extraction, data cleaning, entity resolution, and master CSV generation (master_wasreb_18.csv).
• [x] Week 2: Exploratory Data Analysis (EDA) and visual storytelling on Non-Revenue Water and financial sustainability.
• [x] Week 3: Utility clustering and regression modeling to identify key drivers of O&M cost coverage.
• [x] Week 4: Interactive Streamlit dashboard deployment (Live App).