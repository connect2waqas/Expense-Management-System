# Expense Management System

A command-line Personal Expense and Budget Management System built with Python. The application helps users manage income, expenses, monthly budgets, financial reports, and CSV exports using modular programming, object-oriented design, and local JSON storage.

## 1. Project Overview

The Expense Management System is a standalone Python application designed to simplify personal financial management.

Users can record income and expenses, organize transactions into categories, establish monthly spending limits, monitor budget utilization, generate financial reports, and export transaction records to CSV.

The application uses local JSON files for persistent storage and supports Pakistani Rupees (PKR).

## 2. Features

### Transaction Management

- Add income and expense transactions.
- View all recorded transactions.
- Search transactions by ID.
- Filter transactions by category.
- Filter transactions by date range.
- Update existing transactions.
- Delete transactions.
- Validate transaction amounts, dates, and categories.

### Budget Management

- Create overall monthly budgets.
- Create category-specific monthly budgets.
- View all budgets.
- View budget summaries.
- Calculate total spending and remaining budget.
- Detect when budget limits are reached or exceeded.
- Update and delete budgets.

### Financial Reporting

- Generate monthly financial summaries.
- Calculate total income and expenses.
- Calculate net recorded balance.
- Generate date-range financial summaries.
- Display category-wise expenses.
- Identify the highest spending category.
- Display transaction counts.

### CSV Export

- Export transaction records to CSV.
- Preserve monetary values using decimal representation.
- Include transaction IDs, types, amounts, categories, dates, and descriptions.

## 3. Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.11+ | Primary programming language |
| Object-Oriented Programming | Domain models and application design |
| JSON | Local data persistence |
| CSV | Transaction data export |
| Decimal | Accurate monetary calculations |
| unittest | Automated testing |
| Git and GitHub | Version control and collaboration |

## 4. Transaction Categories

### Income categories

- Salary
- Freelancing
- Business
- Investment
- Gift
- Other

### Expense categories

- Food
- Transport
- Education
- Shopping
- Healthcare
- Entertainment
- Bills
- Other

## 5. Project Architecture

The application follows a layered architecture with separation of concerns.

| Layer | Responsibility |
| --- | --- |
| CLI | User interaction and menus |
| Services | Business logic and financial calculations |
| Models | Transaction and budget domain objects |
| Storage | JSON data persistence |
| Utils | Shared validation, constants, paths, and monetary utilities |

This structure makes individual components easier to test, debug, maintain, and extend.

## 6. Project Structure

```text
Expense-Management-System/
│
├── expense_tracker/
│   ├── main.py
│   │
│   ├── cli/
│   │   ├── input_helpers.py
│   │   ├── main_menu.py
│   │   ├── transaction_menu.py
│   │   ├── budget_menu.py
│   │   ├── report_menu.py
│   │   └── export_menu.py
│   │
│   ├── models/
│   │   ├── transaction.py
│   │   └── budget.py
│   │
│   ├── services/
│   │   ├── transaction_service.py
│   │   ├── budget_service.py
│   │   ├── reporting_service.py
│   │   └── csv_export_service.py
│   │
│   ├── storage/
│   │   ├── transaction_storage.py
│   │   ├── budget_storage.py
│   │   └── json_file.py
│   │
│   └── utils/
│       ├── constants.py
│       ├── money.py
│       └── paths.py
│
├── data/
│   ├── transactions.json
│   └── budgets.json
│
├── docs/
│   ├── architecture.md
│   └── requirements.md
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Setup

### Prerequisites

- Python 3.11 or newer.
- Git.
- Windows 10 or newer, for the documented development environment.

### Clone the repository

```bash
git clone https://github.com/connect2waqas/Expense-Management-System.git
```

### Navigate to the project directory

```bash
cd Expense-Management-System
```

### Run the application

```bash
python -m expense_tracker.main
```

## 8. Running the Application

After launching the application, the main menu provides the following options:

1. Transaction Management
2. Budget Management
3. Financial Reports
4. Export Transactions
5. Exit Application

Select an option and follow the displayed instructions.

## 9. Data Storage

The application stores its data locally using JSON files:

- `data/transactions.json`: Transaction records.
- `data/budgets.json`: Budget records.

Financial amounts are represented using Python's Decimal type to maintain monetary precision.

The initial version uses Pakistani Rupees (PKR) and does not require banking integration, cloud storage, or an external database.

## 10. Running Automated Tests

The project uses Python's built-in `unittest` framework.

Run the complete test suite:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The current development version has successfully passed **290 automated tests**.

The tests cover:

- Domain model validation.
- Transaction management.
- Budget management.
- JSON storage.
- Input validation.
- Financial reporting.
- CSV export.
- CLI menus and application navigation.

## 11. Project Documentation

Additional technical documentation is available in the `docs/` directory:

- `docs/requirements.md`: Software requirements specification.
- `docs/architecture.md`: Software architecture documentation.

## 12. Future Improvements

Potential future enhancements include:

- Interactive financial dashboards.
- Graphical user interface.
- Data visualization using Matplotlib.
- Advanced spending analytics.
- SQLite database integration.
- Automated budget notifications.
- Unit and integration test expansion.

## 13. Contribution

Contributions, improvements, and suggestions are welcome.

For substantial changes, create a separate feature branch and submit a pull request for review.

## 14. License

A license has not yet been specified for this project.

---

**Developed as a collaborative Python software engineering project.**
