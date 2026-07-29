#!/usr/bin/env python3
"""
Smart Expense Analyzer
A CLI tool to analyze expense data from CSV files and generate insights.

Usage:
    python main.py expenses.csv
    python main.py expenses.csv --month 1 --year 2025
    python main.py expenses.csv --output html
"""

import argparse
import sys
from analyzer import ExpenseAnalyzer
from report_generator import ReportGenerator


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Analyze expense data from a CSV file",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py sample_expenses.csv
  python main.py expenses.csv --month 3 --year 2025
  python main.py expenses.csv --output html
        """
    )
    parser.add_argument("file", help="Path to CSV file with expense data")
    parser.add_argument("--month", "-m", type=int, choices=range(1, 13),
                        metavar="[1-12]", help="Filter by month")
    parser.add_argument("--year", "-y", type=int, help="Filter by year")
    parser.add_argument("--output", "-o", choices=["text", "html"],
                        default="text", help="Output format (default: text)")
    parser.add_argument("--top", "-t", type=int, default=5,
                        help="Number of top expenses to show (default: 5)")
    return parser.parse_args()


def main():
    args = parse_arguments()

    print(f"\nLoading data from: {args.file}")

    try:
        analyzer = ExpenseAnalyzer(args.file, top_n=args.top)
        analyzer.load_data()

        if args.month or args.year:
            analyzer.filter_by_period(month=args.month, year=args.year)
            print(f"Filtered for: Month={args.month or 'all'}, Year={args.year or 'all'}")

        insights = analyzer.generate_insights()

        generator = ReportGenerator(insights)

        if args.output == "html":
            output_file = "expense_report.html"
            generator.generate_html(output_file)
            print(f"\nHTML report saved to: {output_file}")
        else:
            generator.print_report()

    except FileNotFoundError:
        print(f"\nError: File '{args.file}' not found.")
        sys.exit(1)
    except ValueError as e:
        print(f"\nError: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
