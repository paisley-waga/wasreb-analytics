💧 Kenyan Water Utilities Performance Analysis (WASREB Impact Report 18)

An end-to-end data extraction, cleaning, and analytics pipeline benchmarking 94 regulated Water Service Providers (WSPs) across Kenya using data from the Water Services Regulatory Board (WASREB) Impact Report Issue No. 18 (FY 2024/25).

🎯 Project Objectives

• Automate PDF Data Extraction: Parse multi-column and vertically rotated tables from official WASREB regulatory reports into structured, analysis-ready datasets.
• Entity Resolution & Cleaning: Standardize utility names, decode custom PDF font encodings, categorize providers by size (Very Large, Large, Medium, Small, Private), and merge general operational data with the 9 ranked Key Performance Indicators (KPIs).
• Sector Benchmarking (In Progress): Analyze drivers of Non-Revenue Water (NRW), Operation & Maintenance (O&M) cost coverage, water quality compliance, and service disparities across utility tiers.

📂 Repository Structure


File	Description
01_extract_data.ipynb
	Python ETL notebook extracting, cleaning, and merging Tables 3.2 and 3.4 from Impact Report 18.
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
• [ ] Week 2: Exploratory Data Analysis (EDA) and visual storytelling on Non-Revenue Water and financial sustainability.
• [ ] Week 3: Utility clustering and regression modeling to identify key drivers of O&M cost coverage.
• [ ] Week 4: Interactive dashboard deployment.
