# A/B Testing Framework for E-Commerce Retention

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Production--Ready-success.svg)]()

Statistical validation framework for testing whether a 15% discount code increases customer retention by ≥20%. Validates a $1.3M retention strategy before implementation using rigorous experimental design.

---

## 🎯 Business Problem

**Challenge:** E-commerce platform experiencing 97% customer churn after first purchase (vs. 20-30% industry benchmark).

**Proposed Solution:** Send 15% discount code via email 7 days after first purchase.

**Question:** Does this intervention increase repeat purchase rate by at least 20%?

**Risk:** Campaign costs $233K. Need statistical proof before spending.

---

## 📊 Key Results

| Metric | Value |
|--------|-------|
| **Required Sample Size** | 13,887 per group (27,774 total) |
| **Detected Lift** | 19.90% |
| **P-Value** | 0.0053 (highly significant) |
| **Expected ROI** | 105% ($11.4K net profit) |
| **Decision** | **LAUNCH CAMPAIGN** ✅ |

---

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/sriramwork/ab-testing-framework.git
cd ab-testing-framework
pip install -r requirements.txt
```

### Run Framework
```bash
# Run with simulated data
python main.py

# Run with real Olist data (place CSV in data/ folder first)
python run_olist_real.py
```

**Output:** Results saved to `outputs/experiment_results.png`

---

## 🏗️ Framework Components
```
ab-testing-framework/
├── src/
│   ├── power_analysis.py       # Sample size calculations
│   ├── randomization.py        # Stratified group assignment
│   ├── statistical_tests.py    # Hypothesis testing
│   ├── business_logic.py       # ROI analysis
│   ├── simulation.py           # Monte Carlo validation
│   └── visualization.py        # Result charts
├── main.py                     # Run complete analysis
└── run_olist_real.py          # Real data integration
```

---

## 🔬 Methodology

### 1. Power Analysis
Calculates required sample size to detect 20% lift with 80% power.

**Parameters:**
- Baseline conversion: 3%
- Target lift: 20% (relative)
- Power: 80%
- Significance: α = 0.05
- **Result: 13,887 users per group**
```python
from src.power_analysis import calculate_sample_size

n = calculate_sample_size(baseline=0.03, target_lift=0.20)
# Returns: 13,887
```

---

### 2. Stratified Randomization
Ensures balanced control/treatment groups across customer segments.

| Segment | Control | Treatment |
|---------|---------|-----------|
| High-Value | 1,388 | 1,388 |
| Medium-Value | 4,156 | 4,155 |
| Low-Value | 8,343 | 8,344 |
```python
from src.randomization import create_stratified_split

control, treatment = create_stratified_split(customers_df, strata_col='segment')
```

---

### 3. Statistical Testing
Proportions Z-test with effect size calculation.

**Results:**
- Control rate: 3.00%
- Treatment rate: 3.60%
- Relative lift: 19.90%
- P-value: 0.0053
- **Conclusion: Statistically significant** ✅
```python
from src.statistical_tests import run_test

results = run_test(control_rate=0.03, treatment_rate=0.036, 
                   n_control=13887, n_treatment=13887)
```

---

### 4. Business ROI Analysis
Connects statistical results to financial decisions.

**Financial Model:**
- Campaign cost: $233,000
- Average order value: $160
- Targeted customers: 97,000 churned users
- Expected returners: 11,000+
- **Net profit: $11,403**
- **ROI: 105%**
```python
from src.business_logic import calculate_roi

roi = calculate_roi(lift=0.199, campaign_cost=233000, customer_value=160)
```

---

### 5. Monte Carlo Simulation
Validates framework via simulated experiments.
```python
from src.simulation import run_simulation

results = run_simulation(n_iterations=10000)
# Validates detection power and Type I error rate
```

---

## 📈 Features

- ✅ **Rigorous Power Analysis** - Proper sample size calculation using Cohen's h
- ✅ **Stratified Randomization** - Prevents segment bias
- ✅ **Hypothesis Testing** - Two-tailed proportions Z-test
- ✅ **Business ROI Framework** - Financial impact quantification
- ✅ **Monte Carlo Validation** - Framework accuracy verification
- ✅ **Real Data Integration** - Works with Olist dataset (99K+ customers)
- ✅ **Production Exports** - CSV ready for marketing deployment
- ✅ **Professional Visualization** - Publication-quality charts

---

## 🛠️ Tech Stack

**Core:** Python 3.12, NumPy, pandas, SciPy

**Statistics:** statsmodels (power analysis), scipy.stats (hypothesis testing)

**Visualization:** matplotlib, seaborn

---

## 📖 Example Output
```
======================================================================
POWER ANALYSIS RESULTS
======================================================================
Baseline Conversion Rate:        3.00%
Target Conversion Rate:          3.60%
Required Sample Size (per group): 13,887
Total Sample Size:                27,774
======================================================================

--- STATISTICAL TEST RESULTS ---
Control Rate:   3.00%
Treatment Rate: 3.60%
Relative Lift:  19.90%
P-Value:        0.0053
Significant:    ✅ TRUE

--- BUSINESS IMPACT ANALYSIS ---
Net Profit:     $11,402.74
ROI:            105.01%

✅ DECISION: LAUNCH CAMPAIGN
```

---

## 🎓 What This Demonstrates

**Statistical Rigor:**
- Power analysis and sample size calculation
- Effect size computation (Cohen's h)
- Proper hypothesis testing with significance levels

**Experimental Design:**
- Stratified randomization to prevent bias
- Balance verification across customer segments

**Business Acumen:**
- ROI-based decision framework
- Financial impact quantification
- Risk assessment before $233K spend

**Production Thinking:**
- Modular architecture (7 Python modules)
- Real data integration (Olist dataset)
- Actionable outputs (marketing CSV export)

**Data Science Workflow:**
- End-to-end pipeline: problem → design → analysis → decision
- Reproducible research
- Professional documentation

---

## 📚 Dataset

**Olist Brazilian E-Commerce Dataset**

99,441 real customer transactions from Brazilian marketplace.

Download: [Kaggle - Olist Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Place `olist_orders_dataset.csv` in `data/` folder to run real analysis.

---

## 📧 Contact

**Sriram Manikyala**  
MS Data Science, University of Arizona (Class of 2026)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://linkedin.com/in/sriram0712)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/sriramwork)

Open to Data Analyst / Data Scientist roles starting May 2026.

---

## 📝 License

Educational and portfolio use.

---

**Built February 2026 | Part of Professional Portfolio**
