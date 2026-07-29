"""
Report Generator — Formats and outputs expense analysis reports.
Supports plain text (terminal) and HTML output.
"""

from typing import Dict, Any


class ReportGenerator:
    """Generates expense reports in text or HTML format."""

    LINE = "=" * 55

    def __init__(self, insights: Dict[str, Any]):
        self.insights = insights

    def print_report(self) -> None:
        """Print a formatted report to the terminal."""
        if "error" in self.insights:
            print(f"\n{self.insights['error']}")
            return

        i = self.insights
        s = i["summary"]

        print(f"\n{self.LINE}")
        print("          SMART EXPENSE ANALYSIS REPORT")
        print(self.LINE)
        print(f"  Period : {i['period']['start']}  to  {i['period']['end']}")
        print(f"  Days   : {i['period']['days']} days analyzed")
        print(self.LINE)

        print("\n  SPENDING OVERVIEW")
        print(f"  {'Total Spent':<30} ₹{s['total_spent']:>10,.2f}")
        print(f"  {'Total Transactions':<30} {s['total_transactions']:>10}")
        print(f"  {'Average per Transaction':<30} ₹{s['average_per_transaction']:>10,.2f}")
        print(f"  {'Daily Average':<30} ₹{s['daily_average']:>10,.2f}")
        print(f"  {'Largest Single Expense':<30} ₹{s['max_single_expense']:>10,.2f}")

        print(f"\n{self.LINE}")
        print("  SPENDING BY CATEGORY")
        print(self.LINE)
        print(f"  {'Category':<18} {'Total':>10}  {'%':>5}  {'Txns':>5}  Chart")
        print(f"  {'-'*18} {'-'*10}  {'-'*5}  {'-'*5}  {'-'*15}")

        for cat, data in i["category_summary"].items():
            bar_len = int(data["percentage"] / 5)
            bar = "█" * bar_len
            print(f"  {cat:<18} ₹{data['total']:>9,.2f}  {data['percentage']:>4.1f}%  "
                  f"{data['count']:>5}  {bar}")

        print(f"\n  Highest Spending: {i['highest_spending_category']}")

        print(f"\n{self.LINE}")
        print(f"  TOP {len(i['top_expenses'])} EXPENSES")
        print(self.LINE)
        for idx, exp in enumerate(i["top_expenses"], 1):
            print(f"  {idx}. {exp['title']:<28} ₹{exp['amount']:>8,.2f}  [{exp['category']}]")

        print(f"\n{self.LINE}")
        print("  MONTHLY TREND")
        print(self.LINE)
        max_monthly = max(i["monthly_trend"].values()) if i["monthly_trend"] else 1
        for month, amount in i["monthly_trend"].items():
            bar_len = int((amount / max_monthly) * 20)
            bar = "█" * bar_len
            print(f"  {month}  ₹{amount:>10,.2f}  {bar}")

        print(f"\n{self.LINE}\n")

    def generate_html(self, output_file: str) -> None:
        """Generate an HTML report file."""
        if "error" in self.insights:
            print(self.insights["error"])
            return

        i = self.insights
        s = i["summary"]

        stat_cards = f"""
            <div class="stat-card"><div class="stat-value">₹{s['total_spent']:,.2f}</div><div class="stat-label">Total Spent</div></div>
            <div class="stat-card"><div class="stat-value">{s['total_transactions']}</div><div class="stat-label">Transactions</div></div>
            <div class="stat-card"><div class="stat-value">₹{s['daily_average']:,.2f}</div><div class="stat-label">Daily Average</div></div>
            <div class="stat-card"><div class="stat-value">{i['highest_spending_category']}</div><div class="stat-label">Top Category</div></div>
        """

        cat_rows = ""
        for cat, data in i["category_summary"].items():
            cat_rows += f"""
                <tr>
                    <td>{cat}</td>
                    <td>₹{data['total']:,.2f}</td>
                    <td>{data['count']}</td>
                    <td>₹{data['average']:,.2f}</td>
                    <td>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width:{data['percentage']}%"></div>
                        </div>
                        {data['percentage']}%
                    </td>
                </tr>"""

        exp_rows = ""
        for idx, exp in enumerate(i["top_expenses"], 1):
            exp_rows += f"""
                <tr>
                    <td>{idx}</td>
                    <td>{exp['date']}</td>
                    <td>{exp['title']}</td>
                    <td>₹{exp['amount']:,.2f}</td>
                    <td><span class="badge">{exp['category']}</span></td>
                </tr>"""

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Expense Report</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: #f5f7fa; color: #333; padding: 24px; }}
        h1 {{ font-size: 24px; color: #1a1a2e; margin-bottom: 4px; }}
        .period {{ color: #666; font-size: 14px; margin-bottom: 24px; }}
        .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 16px; margin-bottom: 32px; }}
        .stat-card {{ background: white; border-radius: 12px; padding: 20px; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
        .stat-value {{ font-size: 22px; font-weight: 600; color: #1a1a2e; }}
        .stat-label {{ font-size: 12px; color: #888; margin-top: 4px; }}
        .section {{ background: white; border-radius: 12px; padding: 24px; margin-bottom: 24px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
        h2 {{ font-size: 16px; font-weight: 600; margin-bottom: 16px; color: #1a1a2e; }}
        table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
        th {{ background: #f8f9ff; padding: 10px 12px; text-align: left; font-weight: 500; color: #666; border-bottom: 1px solid #eee; }}
        td {{ padding: 10px 12px; border-bottom: 1px solid #f0f0f0; }}
        tr:last-child td {{ border-bottom: none; }}
        .progress-bar {{ display: inline-block; width: 80px; height: 6px; background: #eee; border-radius: 3px; margin-right: 6px; vertical-align: middle; }}
        .progress-fill {{ height: 100%; background: #4f46e5; border-radius: 3px; }}
        .badge {{ background: #ede9fe; color: #4f46e5; padding: 2px 8px; border-radius: 4px; font-size: 12px; font-weight: 500; }}
    </style>
</head>
<body>
    <h1>Expense Analysis Report</h1>
    <div class="period">Period: {i['period']['start']} to {i['period']['end']} &bull; {i['period']['days']} days</div>

    <div class="stats">{stat_cards}</div>

    <div class="section">
        <h2>Spending by Category</h2>
        <table>
            <tr><th>Category</th><th>Total</th><th>Transactions</th><th>Average</th><th>Share</th></tr>
            {cat_rows}
        </table>
    </div>

    <div class="section">
        <h2>Top {len(i['top_expenses'])} Expenses</h2>
        <table>
            <tr><th>#</th><th>Date</th><th>Title</th><th>Amount</th><th>Category</th></tr>
            {exp_rows}
        </table>
    </div>
</body>
</html>"""

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html)
