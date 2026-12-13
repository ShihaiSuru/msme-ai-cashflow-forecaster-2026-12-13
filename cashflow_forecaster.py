"""
MSME AI Cash Flow Forecaster - Starter Script
============================================
A practical demo tool for Indian MSMEs to forecast cash flow
from historical transaction data.

Usage:
    python cashflow_forecaster.py

Customize:
    - STARTING_CASH
    - FORECAST_DAYS
    - Sample data file
"""

import pandas as pd
from datetime import datetime, timedelta
import numpy as np

# -------------------- Configuration --------------------
STARTING_CASH = 250000.0          # Starting cash balance in INR
FORECAST_DAYS = 30                # Number of days to forecast
DATA_FILE = "sample_transactions.csv"

# -------------------- Load Data --------------------
def load_transactions(filepath: str) -> pd.DataFrame:
    """Load and prepare transaction data."""
    df = pd.read_csv(filepath, parse_dates=["date"])
    df = df.sort_values("date").reset_index(drop=True)
    print(f"Loaded {len(df)} transactions from {df['date'].min().date()} to {df['date'].max().date()}")
    return df

# -------------------- Daily Aggregation --------------------
def compute_daily_cashflow(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate to daily net cash flow."""
    daily = df.groupby("date")["amount"].sum().reset_index()
    daily.columns = ["date", "net_flow"]
    
    # Fill missing dates
    full_range = pd.date_range(daily["date"].min(), daily["date"].max(), freq="D")
    daily = daily.set_index("date").reindex(full_range, fill_value=0).rename_axis("date").reset_index()
    return daily

# -------------------- Simple Forecast --------------------
def forecast_cashflow(daily: pd.DataFrame, starting_cash: float, days: int) -> pd.DataFrame:
    """
    Simple forecasting method:
    - Use recent 14-day moving average for expected daily flow
    - Apply a light trend based on overall period
    Suitable starter; replace with Prophet / ML later.
    """
    recent = daily["net_flow"].tail(14)
    avg_daily = recent.mean()
    
    # Simple linear trend on last 30 days if available
    if len(daily) >= 30:
        y = daily["net_flow"].tail(30).values
        x = np.arange(len(y))
        slope = np.polyfit(x, y, 1)[0]
    else:
        slope = 0.0
    
    last_date = daily["date"].max()
    forecast_dates = [last_date + timedelta(days=i+1) for i in range(days)]
    
    projected_flows = []
    for i in range(days):
        # Base average + decaying trend effect
        flow = avg_daily + (slope * (i + 1) * 0.5)
        projected_flows.append(round(flow, 2))
    
    forecast_df = pd.DataFrame({
        "date": forecast_dates,
        "projected_flow": projected_flows
    })
    
    # Running cash balance
    balances = []
    current = starting_cash
    # First compute historical ending balance if needed, but for demo we use given starting
    for flow in projected_flows:
        current += flow
        balances.append(round(current, 2))
    
    forecast_df["projected_balance"] = balances
    return forecast_df

# -------------------- Analysis & Reporting --------------------
def analyze_and_report(forecast: pd.DataFrame, starting_cash: float):
    """Print useful insights for MSME owner."""
    print("\n" + "="*60)
    print("CASH FLOW FORECAST REPORT")
    print("="*60)
    print(f"Starting cash balance: ₹{starting_cash:,.0f}")
    print(f"Forecast horizon: {len(forecast)} days\n")
    
    print(forecast[["date", "projected_flow", "projected_balance"]].to_string(index=False))
    
    min_balance = forecast["projected_balance"].min()
    min_date = forecast.loc[forecast["projected_balance"].idxmin(), "date"]
    
    print("\n" + "-"*60)
    print(f"Lowest projected balance: ₹{min_balance:,.0f} on {min_date.date()}")
    
    shortfall_days = forecast[forecast["projected_balance"] < 0]
    if not shortfall_days.empty:
        print(f"\n⚠️  Projected shortfall on {len(shortfall_days)} day(s):")
        for _, row in shortfall_days.iterrows():
            print(f"   {row['date'].date()}: ₹{row['projected_balance']:,.0f}")
        print("\nRecommendation: Arrange working capital (OD, invoice discounting, or delay non-critical payments).")
    else:
        print("\n✅ No projected cash shortfall in the forecast period.")
    
    # Rough working capital need estimate
    avg_outflow = abs(forecast[forecast["projected_flow"] < 0]["projected_flow"].mean()) if any(forecast["projected_flow"] < 0) else 0
    print(f"\nEstimated average daily outflow: ₹{avg_outflow:,.0f}")
    print(f"Suggested working capital buffer (15 days): ₹{avg_outflow * 15:,.0f}")

# -------------------- Main --------------------
def main():
    print("MSME AI Cash Flow Forecaster")
    print("Focused on practical Indian MSME cash management\n")
    
    df = load_transactions(DATA_FILE)
    daily = compute_daily_cashflow(df)
    
    # For demo, we override starting cash; in production derive from last known balance
    forecast = forecast_cashflow(daily, STARTING_CASH, FORECAST_DAYS)
    analyze_and_report(forecast, STARTING_CASH)
    
    print("\n" + "="*60)
    print("Next steps: Replace sample data with your bank/UPI exports.")
    print("Extend with real AI models, GST calendar, or dashboard.")
    print("="*60)

if __name__ == "__main__":
    main()
