💧 Kenyan Water Utilities Performance Analysis (WASREB Impact Report 18)

An end-to-end data extraction, cleaning, and analytics pipeline benchmarking 94 regulated Water Service Providers (WSPs) across Kenya using data from the Water Services Regulatory Board (WASREB) Impact Report Issue No. 18 (FY 2024/25).

🎯 Project Objectives

• Automate PDF Data Extraction: Parse multi-column and vertically rotated tables from official WASREB regulatory reports into structured, analysis-ready datasets.
• Entity Resolution & Cleaning: Standardize utility names, decode custom PDF font encodings, categorize providers by size (Very Large, Large, Medium, Small, Private), and merge general operational data with the 9 ranked Key Performance Indicators (KPIs).
• Sector Benchmarking & Modeling: Analyze drivers of Non-Revenue Water (NRW), Operation & Maintenance (O&M) cost coverage, water quality compliance, and service disparities across utility tiers.

🔍 Key Findings (Week 2 Exploratory Data Analysis)


1. The Private vs. Public Performance Divide

• Private utilities (Tatu City, Kiamumbi, Runda) outperform every public tier, averaging 13.7% Non-Revenue Water (NRW) (beating WASREB's ≤20% sector benchmark) and 108.0% O&M Cost Coverage, with all three finishing inside the national Top 6.
• Public utility tiers average between 35.9% (Small) and 49.6% (Medium) water loss, while Medium (66.8%) and Small (67.0%) utilities fall roughly 33% short of covering day-to-day operating costs.

2. Urban Giants Lag Behind Mid-Sized Leaders

• Despite serving Kenya's largest populations, Nairobi ranks 34th (Total Score: 104, 54% NRW) and Mombasa ranks 59th (Total Score: 75, 61% NRW).
• Meanwhile, Nakuru Urban (171, Rank 1 public), Nyeri (170, Rank 2 public, 18% NRW), and Kisumu (158, Rank 5) show that large public utilities can achieve top-tier operational efficiency.

3. What Actually Drives Financial Survival (O&M Cost Coverage)?

• Correlation analysis reveals that Water Coverage (+0.67), Staff Productivity (-0.63 — fewer staff per 1,000 connections), Hours of Supply (+0.52), and Revenue Collection Efficiency (+0.45) are far stronger predictors of breaking even than NRW alone (-0.19).
• Several Very Large and Large urban utilities still achieve 100%–140% O&M cost coverage despite high water losses (40%–75%), cushioned by dense commercial customer bases.

📂 Repository Structure


File	Description
01_extract_data.ipynb
	Python ETL notebook extracting, cleaning, and merging Tables 3.2 and 3.4 from Impact Report 18.
02_eda_analysis.ipynb
	Exploratory Data Analysis notebook investigating KPI correlations, urban rankings, and financial sustainability.
wasreb_18_table_3_2_general_data.csv
	Cleaned general operational metrics (service area population, active connections, staffing) for all 94 utilities.
wasreb_18_table_3_4_kpis.csv
	Cleaned performance scores across all 9 WASREB KPIs, labeled by ownership and utility size tier.
master_wasreb_18.csv
	Unified 94-utility master dataset combining general metrics and KPI benchmarks.


🛠️ Tools & Workflow

• Language & Libraries: Python (pandas, pdfplumber, matplotlib, seaborn)
• Environment: VS Code, Jupyter Notebooks, Git/GitHub on Fedora Linux
• Development Workflow: Built using AI-assisted pair programming for rapid PDF parsing diagnostics and pipeline verification.

🚀 Roadmap

• [x] Week 1: PDF table extraction, data cleaning, entity resolution, and master CSV generation (master_wasreb_18.csv).
• [x] Week 2: Exploratory Data Analysis (EDA) and visual storytelling on Non-Revenue Water and financial sustainability.
• Week 3: Utility clustering and regression modeling to identify key drivers of O&M cost coverage.
• Week 4: Interactive dashboard deployment.