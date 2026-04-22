# Power BI Build Guide
# Olist E-Commerce Customer Churn Analytics
# ============================================================
# Follow these steps in order. Takes ~2–3 hours.
# ============================================================


## PREREQUISITES
- Power BI Desktop installed (free: https://powerbi.microsoft.com/desktop)
- Run both Python notebooks first to generate all CSVs in /output/
- Have dax_measures.txt open in a text editor alongside Power BI


## ─────────────────────────────────────────────────────────────
## STEP 1: LOAD DATA
## ─────────────────────────────────────────────────────────────

1. Open Power BI Desktop → Get Data → Text/CSV
2. Load these files from your /output/ folder (one by one):
   - customers_churn.csv      ← main customer table
   - customers_scored.csv     ← churn probability scores
   - orders_enriched.csv      ← order-level detail
   - rfm_summary.csv          ← segment aggregates
   - state_summary.csv        ← geo aggregates
   - monthly_trends.csv       ← time series

3. Click "Transform Data" to open Power Query
4. For customers_churn and customers_scored:
   - Select "churned" column → Change Type → Whole Number
   - Select "churn_probability" (scored) → Change Type → Decimal Number
5. Click "Close & Apply"


## ─────────────────────────────────────────────────────────────
## STEP 2: BUILD THE DATA MODEL
## ─────────────────────────────────────────────────────────────

1. Go to Model View (icon on left sidebar)
2. You should see all 6 tables. Arrange them so customers_churn is in the center.
3. Create these relationships (drag and drop):
   - customers_churn[customer_unique_id] → customers_scored[customer_unique_id]  (1:1)
   - orders_enriched[customer_unique_id] → customers_churn[customer_unique_id]   (Many:1)
4. rfm_summary, state_summary, monthly_trends are standalone lookup tables — 
   no relationships needed (use them as direct visual sources).


## ─────────────────────────────────────────────────────────────
## STEP 3: ADD DAX MEASURES
## ─────────────────────────────────────────────────────────────

1. Select the customers_churn table in the Fields pane
2. Home tab → New Measure
3. Copy each measure from dax_measures.txt and paste into the formula bar
4. Press Enter, rename the measure if needed
5. Repeat for all measures

TIP: Add measures in the order they appear in dax_measures.txt — 
some depend on earlier ones.


## ─────────────────────────────────────────────────────────────
## STEP 4: BUILD PAGE 1 — EXECUTIVE OVERVIEW
## ─────────────────────────────────────────────────────────────

Theme: Dark background (#1a1a2e), white text, accent colors: #e74c3c (churn), #2ecc71 (retained)

Layout:
┌──────────────────────────────────────────────────────────────┐
│  HEADER: "Olist Customer Churn Analytics"   [Date slicer]    │
├───────────┬───────────┬───────────┬───────────┬─────────────┤
│  Total    │  Churned  │  Churn    │ Revenue   │  Avg Review │
│ Customers │ Customers │  Rate     │ at Risk   │   Score     │
│  [Card]   │  [Card]   │  [Card]   │  [Card]   │   [Card]    │
├───────────────────────┬──────────────────────────────────────┤
│  Churn by RFM Segment │  Monthly Order Volume Trend          │
│  [Bar Chart]          │  [Line Chart]                        │
├───────────────────────┴──────────────────────────────────────┤
│  Churn Risk Distribution (Low / Medium / High)               │
│  [Donut Chart]                     [Clustered Bar]           │
└──────────────────────────────────────────────────────────────┘

Visuals to add:
a) 5× Card visuals → assign KPI measures from dax_measures.txt
b) Bar Chart: rfm_segment on X-axis, [Segment Churn Rate] on Y-axis
   Sort descending. Color by segment (manual colors).
c) Line Chart: monthly_trends[order_yearmonth] on X, [Monthly Revenue] on Y
d) Donut Chart: customers_scored[churn_risk_tier], Count of customers
   Colors: Low=#2ecc71, Medium=#f39c12, High=#e74c3c
e) Add slicer: customers_churn[customer_state]


## ─────────────────────────────────────────────────────────────
## STEP 5: BUILD PAGE 2 — RFM SEGMENTATION
## ─────────────────────────────────────────────────────────────

Layout:
┌─────────────────────────────────────────────────────────┐
│  Slicer: rfm_segment                                    │
├──────────────┬──────────────┬───────────────────────────┤
│ Segment Count│  Avg Spend   │  Segment Revenue Share    │
│   [Card]     │   [Card]     │       [Card]              │
├──────────────┴──────────────┴───────────────────────────┤
│  RFM Scatter: Recency vs Frequency (colored by segment) │
│  [Scatter Chart]                                        │
├─────────────────────────┬───────────────────────────────┤
│  Avg Spend by Segment   │  Churn Rate by Segment        │
│  [Bar Chart]            │  [Bar Chart]                  │
└─────────────────────────┴───────────────────────────────┘

Key visuals:
a) Scatter Chart: X=recency_days, Y=order_count, Size=total_spend, 
   Legend=rfm_segment. Use customers_churn table.
b) Stacked bar: segment on Y, customer count colored by churned (0/1)
c) Table visual: rfm_summary table showing all columns with data bars


## ─────────────────────────────────────────────────────────────
## STEP 6: BUILD PAGE 3 — CHURN DRIVERS
## ─────────────────────────────────────────────────────────────

Layout:
┌─────────────────────────────────────────────────────────┐
│  [Churned Avg Delay] vs [Retained Avg Delay]  [Cards]   │
│  [Churned Avg Review] vs [Retained Avg Review] [Cards]  │
├──────────────────────────┬──────────────────────────────┤
│ Delivery Delay vs Churn  │ Review Score vs Churn        │
│ [Clustered Bar]          │ [Clustered Bar]              │
├──────────────────────────┴──────────────────────────────┤
│  Churn Rate by Payment Type                             │
│  [Bar Chart]                                            │
├─────────────────────────────────────────────────────────┤
│  Churn Probability Distribution                         │
│  [Histogram using customers_scored]                     │
└─────────────────────────────────────────────────────────┘

Key visuals:
a) Clustered bar: churned (0/1) on X-axis, avg_delivery_delay on Y
   → Right-click churned column → Add as Axis → Format labels as "Retained"/"Churned"
b) Bin the churn_probability column (0.1 bins) → show as histogram
c) Add conditional formatting on delivery delay bars using [Delivery Delay Color]


## ─────────────────────────────────────────────────────────────
## STEP 7: BUILD PAGE 4 — GEO VIEW
## ─────────────────────────────────────────────────────────────

1. Add a Filled Map visual (or Shape Map for Brazil states)
   - Location: customer_state
   - Color saturation: [State Churn Rate]
   - Tooltips: [State Customer Volume], [State Revenue At Risk]

2. Add a Bar Chart below:
   - Top 10 states by churn rate
   - Sort descending

3. Add a Table:
   - state_summary table
   - Columns: state, customer_count, churn_rate, avg_delivery_delay, avg_total_spend
   - Add data bars to churn_rate column

NOTE: For Brazil state map to work, Power BI needs to recognize state codes.
      The dataset uses 2-letter Brazilian state codes (SP, RJ, MG, etc.)
      Set the column category: Select column → Column Tools → Data Category → State or Province


## ─────────────────────────────────────────────────────────────
## STEP 8: BUILD PAGE 5 — TREND ANALYSIS
## ─────────────────────────────────────────────────────────────

Layout:
┌─────────────────────────────────────────────────────────┐
│  Line Chart: Monthly Revenue Trend                       │
├──────────────────────────┬──────────────────────────────┤
│  Monthly Avg Review Score│  Monthly % Orders Late       │
│  [Line Chart]            │  [Line Chart]                │
├─────────────────────────────────────────────────────────┤
│  Monthly Orders vs Avg Order Value [Combo Chart]         │
└─────────────────────────────────────────────────────────┘

All use monthly_trends table with order_yearmonth on the X-axis.


## ─────────────────────────────────────────────────────────────
## STEP 9: FORMATTING & POLISH
## ─────────────────────────────────────────────────────────────

Theme:
1. View → Themes → Customize Current Theme
   - Name: "Olist Dark"
   - Background: #1a1a2e
   - Text: #ffffff
   - Accent 1 (primary): #2c7bb6
   - Accent 2 (churn): #e74c3c
   - Accent 3 (retained): #2ecc71

Slicers to add on every page:
- customer_state (dropdown)
- rfm_segment (multi-select)
- order_yearmonth (range slider) — use monthly_trends table

Navigation:
1. Insert → Buttons → Navigator (add page navigation buttons in top right of each page)
2. Label pages clearly: "Overview" | "Segments" | "Churn Drivers" | "Geography" | "Trends"

Final touches:
- Add your name and "Data Source: Olist Brazilian E-Commerce (Kaggle)" as text boxes
- Add last-refreshed date: Insert → Text Box → type today's date
- Format all percentage measures as % with 1 decimal place
- Format all currency measures as "R$ #,##0.00"


## ─────────────────────────────────────────────────────────────
## STEP 10: EXPORT & PUBLISH
## ─────────────────────────────────────────────────────────────

For GitHub:
1. File → Export → Export to PDF → save as "olist_churn_dashboard.pdf"
2. Take screenshots of each page (Windows: Win+Shift+S)
3. Save as: dashboard_p1_overview.png, dashboard_p2_rfm.png, etc.
4. Add screenshots to your GitHub README

For LinkedIn:
- Export page 1 as image (right-click on canvas → Copy visual as image)
- Post the overview screenshot with your analysis story

Save file as: olist_churn_analytics.pbix
