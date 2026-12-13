# MSME AI Cash Flow Forecaster

**Practical AI-assisted cash flow forecasting tool designed for Indian Micro, Small, and Medium Enterprises (MSMEs).**

## The Problem

Indian MSMEs face chronic cash flow challenges:
- Delayed payments from customers (often 60-90+ days)
- Irregular inflows from UPI, bank transfers, and cash sales
- Predictable but large outflows: GST payments, salaries, vendor bills, loan EMIs
- Limited visibility into future cash positions, leading to working capital crunches, high-cost short-term borrowing, or missed opportunities

Most MSMEs still rely on spreadsheets or gut feel. Traditional accounting software lacks simple, forward-looking cash flow intelligence tailored to Indian payment realities.

## The Solution

This project provides a lightweight, extensible starter for building an **AI cash-flow system** that:
- Ingests historical transaction data (UPI, bank statements, invoices)
- Classifies inflows/outflows
- Generates short-term cash flow forecasts (e.g., next 30 days)
- Flags potential shortfalls and estimates working capital needs
- Can be extended with ML models, GST calendars, or real-time bank/UPI integrations

The current starter uses a simple statistical approach (moving average + trend) that runs entirely offline and is easy to understand and improve.

## Features (Starter Version)

- Load transaction CSV data
- Compute daily net cash flow
- Forecast next N days of cash balance
- Highlight days with projected negative balance
- Basic working capital estimate
- Fully commented Python code for easy customization

## Quick Start

### Prerequisites
- Python 3.9+
- pip

### Installation
```bash
git clone https://github.com/ShihaiSuru/msme-ai-cashflow-forecaster-2026-12-13.git
cd msme-ai-cashflow-forecaster-2026-12-13
pip install -r requirements.txt
```

### Run the Demo
```bash
python cashflow_forecaster.py
```

This runs against the included `sample_transactions.csv` and prints a forecast.

### Using Your Own Data
Replace or modify `sample_transactions.csv` with columns:
- `date` (YYYY-MM-DD)
- `description`
- `amount` (positive = inflow, negative = outflow)
- `category` (optional)

Then run the script. Adjust the starting cash balance inside the script as needed.

## Roadmap Ideas (for extension)
- Integrate real UPI/bank statement parsers (PDF/CSV from major Indian banks)
- GST calendar awareness (GSTR-3B due dates, ITC timing)
- Simple ML model (Prophet / scikit-learn) for better seasonality
- Web dashboard (Streamlit / Gradio)
- Working capital loan recommendation logic
- Multi-entity or multi-branch support

## Why This Matters

Better cash flow visibility helps MSMEs:
- Reduce emergency borrowing costs
- Time payments and collections more intelligently
- Approach banks and NBFCs with clearer data for working capital facilities
- Survive seasonal or payment-delay shocks

Built as a practical, founder-oriented demo focused on real Indian MSME pain points.

---

*Created: 2026-12-13*  
*Focus: AI cash-flow systems for Indian MSMEs*
