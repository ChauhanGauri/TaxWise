# TaxWise

**TaxWise** is a modern, interactive Indian income tax calculator and analytics dashboard for FY 2025-26 (AY 2026-27), built with Streamlit and Plotly. It helps users compare the New and Old tax regimes, visualize tax breakdowns, and optimize their tax strategy.

## Features

- Accurate tax calculation for both New and Old Regimes (FY 2025-26)
- Interactive UI: No results shown until user provides input
- Visual analytics: Pie chart for wallet allocation, side-by-side regime comparison
- Modern, responsive design with custom theming
- Supports standard deduction, Section 87A rebate, and all official slabs
- Clear recommendation on which regime is optimal for the user

## How to Run

1. **Install dependencies:**
   ```bash
   pip install streamlit pandas plotly
   ```
2. **Start the app:**
   ```bash
   streamlit run taxCalc.py
   ```
3. **Open in browser:**
   - Visit [http://localhost:8501](http://localhost:8501) after running the above command.

## Usage
- Enter your annual gross salary and eligible deductions.
- The app will display:
  - Estimated tax under both regimes
  - Monthly in-hand salary
  - Tax efficiency
  - Regime recommendation
  - Visual wallet allocation and detailed comparison

## Tax Slabs (FY 2025-26)

**New Regime:**
| Income Range           | Tax Rate |
|------------------------|----------|
| Up to ₹4,00,000        | Nil      |
| ₹4,00,001 – ₹8,00,000  | 5%       |
| ₹8,00,001 – ₹12,00,000 | 10%      |
| ₹12,00,001 – ₹16,00,000| 15%      |
| ₹16,00,001 – ₹20,00,000| 20%      |
| ₹20,00,001 – ₹24,00,000| 25%      |
| Above ₹24,00,000       | 30%      |

**Old Regime:**
- Standard slabs and all major deductions supported

## Customization
- All UI and logic are in `taxCalc.py`.
- Easily extend for future tax years or additional analytics.


---
*TaxWise – Indian Tax Intelligence, FY 2025-26*