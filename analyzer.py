"""
Expense Analyzer — Core analysis logic
Reads CSV data, validates it, and generates spending insights.
"""

import pandas as pd
from typing import Optional, Dict, List, Any


class ExpenseAnalyzer:
    """Analyzes personal expense data from a CSV file."""

    REQUIRED_COLUMNS = {"date", "title", "amount", "category"}

    def __init__(self, file_path: str, top_n: int = 5):
        self.file_path = file_path
        self.top_n = top_n
        self.df: Optional[pd.DataFrame] = None
        self.filtered_df: Optional[pd.DataFrame] = None

    def load_data(self) -> None:
        """Load and validate CSV data."""
        self.df = pd.read_csv(self.file_path)

        # Normalize column names
        self.df.columns = self.df.columns.str.strip().str.lower()

        self._validate_columns()
        self._clean_data()
        self.filtered_df = self.df.copy()

    def _validate_columns(self) -> None:
        """Ensure required columns are present."""
        missing = self.REQUIRED_COLUMNS - set(self.df.columns)
        if missing:
            raise ValueError(
                f"Missing required columns: {missing}. "
                f"CSV must have: date, title, amount, category"
            )

    def _clean_data(self) -> None:
        """Parse and clean raw data."""
        self.df["date"] = pd.to_datetime(self.df["date"], errors="coerce")
        self.df["amount"] = pd.to_numeric(self.df["amount"], errors="coerce")
        self.df["category"] = self.df["category"].str.strip().str.upper()
        self.df["title"] = self.df["title"].str.strip()

        # Drop rows with invalid dates or amounts
        invalid_rows = self.df["date"].isna() | self.df["amount"].isna()
        if invalid_rows.any():
            print(f"Warning: Skipping {invalid_rows.sum()} rows with invalid data.")
        self.df.dropna(subset=["date", "amount"], inplace=True)

    def filter_by_period(self, month: Optional[int] = None, year: Optional[int] = None) -> None:
        """Filter data by month and/or year."""
        df = self.df.copy()
        if month:
            df = df[df["date"].dt.month == month]
        if year:
            df = df[df["date"].dt.year == year]
        self.filtered_df = df

    def generate_insights(self) -> Dict[str, Any]:
        """Generate comprehensive spending insights."""
        df = self.filtered_df

        if df.empty:
            return {"error": "No expense data found for the selected period."}

        total_spent = round(df["amount"].sum(), 2)

        # Category breakdown
        cat_group = df.groupby("category")["amount"]
        category_summary = {
            cat: {
                "total": round(cat_group.get_group(cat).sum(), 2),
                "count": int(cat_group.get_group(cat).count()),
                "average": round(cat_group.get_group(cat).mean(), 2),
                "percentage": round((cat_group.get_group(cat).sum() / total_spent) * 100, 1)
            }
            for cat in cat_group.groups
        }

        # Sort by total descending
        category_summary = dict(
            sorted(category_summary.items(), key=lambda x: x[1]["total"], reverse=True)
        )

        # Monthly trend
        monthly_trend = (
            df.groupby(df["date"].dt.to_period("M"))["amount"]
            .sum()
            .round(2)
        )

        # Top expenses
        top_expenses = (
            df.nlargest(self.top_n, "amount")[["date", "title", "amount", "category"]]
            .assign(date=lambda x: x["date"].dt.strftime("%Y-%m-%d"))
            .to_dict("records")
        )

        # Date range
        date_range_days = max((df["date"].max() - df["date"].min()).days, 1)

        return {
            "period": {
                "start": df["date"].min().strftime("%Y-%m-%d"),
                "end": df["date"].max().strftime("%Y-%m-%d"),
                "days": date_range_days,
            },
            "summary": {
                "total_spent": total_spent,
                "total_transactions": len(df),
                "average_per_transaction": round(df["amount"].mean(), 2),
                "daily_average": round(total_spent / date_range_days, 2),
                "max_single_expense": round(df["amount"].max(), 2),
                "min_single_expense": round(df["amount"].min(), 2),
            },
            "category_summary": category_summary,
            "monthly_trend": {str(k): float(v) for k, v in monthly_trend.items()},
            "top_expenses": top_expenses,
            "highest_spending_category": list(category_summary.keys())[0] if category_summary else "N/A",
        }
