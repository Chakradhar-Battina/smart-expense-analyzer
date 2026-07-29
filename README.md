# Smart Expense Analyzer

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-2.1-150458?style=flat-square&logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)
![Built](https://img.shields.io/badge/Built-October%202024-f97316?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-22c55e?style=flat-square)

A command-line tool to analyze personal expense data from CSV files and generate detailed spending insights — category breakdowns, monthly trends, top expenses, and clean HTML reports.

---

## Architecture

```mermaid
flowchart LR
    A[CSV File] --> B[Document Loader]
    B --> C{Valid Format?}
    C -->|Yes| D[Data Cleaner]
    C -->|No| E[Error Handler]
    D --> F[Expense Analyzer]

    subgraph Analytics Engine
        F --> G[Category Breakdown]
        F --> H[Monthly Trend]
        F --> I[Top Expenses]
        F --> J[Daily Averages]
    end

    G & H & I & J --> K{Output Format}
    K -->|--output text| L[Terminal Report]
    K -->|--output html| M[HTML Report]
```

---

## Features

- **Category breakdown** — spending totals, counts, and percentage share per category
- **Monthly trend** — visualize spending across months with ASCII bar charts
- **Top N expenses** — identify your biggest transactions
- **Date filtering** — analyze any specific month or year
- **HTML export** — clean styled report you can open in any browser
- **Zero setup** — no API keys, no external services, runs fully offline

---

## Tech Stack

| Library | Version | Purpose |
|---------|---------|---------|
| pandas | 2.1.4 | Data loading, cleaning, and aggregation |
| Python | 3.9+ | Core language |

---

## Getting Started

### Prerequisites
- Python 3.9 or higher
- pip

### Installation

```bash
git clone https://github.com/Chakradhar-Battina/smart-expense-analyzer.git
cd smart-expense-analyzer
pip install -r requirements.txt
```

---

## Usage

```bash
# Analyze all expenses in terminal
python main.py sample_expenses.csv

# Filter by month and year
python main.py sample_expenses.csv --month 10 --year 2024

# Export HTML report
python main.py sample_expenses.csv --output html

# Show top 10 expenses (default is 5)
python main.py sample_expenses.csv --top 10
```

### CLI Reference

| Flag | Short | Default | Description |
|------|-------|---------|-------------|
| `--month` | `-m` | all | Filter by month (1–12) |
| `--year` | `-y` | all | Filter by year |
| `--output` | `-o` | text | Output format: `text` or `html` |
| `--top` | `-t` | 5 | Number of top expenses to display |

---

## CSV Format

Your input file must contain these four columns:

| Column | Type | Example |
|--------|------|---------|
| `date` | YYYY-MM-DD | 2024-10-15 |
| `title` | string | Swiggy Dinner |
| `amount` | decimal | 450.00 |
| `category` | string | FOOD |

A sample file (`sample_expenses.csv`) is included to get started immediately.

---

## Sample Output

```
=======================================================
          SMART EXPENSE ANALYSIS REPORT
=======================================================
  Period : 2024-10-01  to  2024-10-31
  Days   : 31 days analyzed
=======================================================

  SPENDING OVERVIEW
  Total Spent                    ₹   18,332.00
  Total Transactions                         28
  Average per Transaction        ₹      654.71
  Daily Average                  ₹      339.48
  Largest Single Expense         ₹    2,300.00

=======================================================
  SPENDING BY CATEGORY
=======================================================
  Category           Total          %   Txns  Chart
  FOOD               ₹  4,810.00  26.2%      8  █████
  UTILITIES          ₹  3,300.00  18.0%      5  ███
  HEALTH             ₹  3,150.00  17.2%      4  ███
  SHOPPING           ₹  2,950.00  16.1%      2  ███
  EDUCATION          ₹  1,699.00   9.3%      2  █

=======================================================
  TOP 5 EXPENSES
=======================================================
  1. Amazon Shopping              ₹  2,300.00  [SHOPPING]
  2. Monthly Grocery              ₹  1,800.00  [FOOD]
  3. Gym Membership               ₹  1,500.00  [HEALTH]
  4. Electricity Bill             ₹  1,200.00  [UTILITIES]
  5. Coursera Subscription        ₹  1,200.00  [EDUCATION]
```

---

## Project Structure

```
smart-expense-analyzer/
├── main.py                 # CLI entry point and argument parsing
├── analyzer.py             # Core data loading and analysis logic
├── report_generator.py     # Text and HTML report formatting
├── requirements.txt        # Python dependencies
├── sample_expenses.csv     # Sample data for testing
└── README.md
```

---

## Changelog

| Version | Date | Notes |
|---------|------|-------|
| v1.2.0 | Dec 2024 | Added HTML report generation |
| v1.1.0 | Nov 2024 | Added monthly trend and top expense tracking |
| v1.0.0 | Oct 2024 | Initial release — CSV parsing and category breakdown |

---

## License

MIT License — see [LICENSE](LICENSE) for details.
