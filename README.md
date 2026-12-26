# Personal Expense Tracker & Budget Analyzer

## Project Overview

Personal Expense Tracker & Budget Analyzer is a Python-based web application developed to help users manage their personal finances efficiently.

The application allows users to record income and expenses, set monthly budgets, monitor spending patterns, analyse savings, and generate financial reports. It provides an interactive dashboard that presents financial summaries, category-wise expenses, and budget utilisation.

## Features

### 1. Dashboard
- Displays total monthly income and expenses.
- Calculates net savings and savings rate.
- Visualises financial data through interactive charts.
- Displays recent transactions.
- Monitors monthly budget utilisation.

### 2. Transaction Management
- Add income and expense transactions.
- View transaction history.
- Edit existing transactions.
- Delete transactions.
- Organise transactions by category.

### 3. Budget Management
- Set monthly budgets for expense categories.
- Update and delete existing budgets.
- Compare actual expenses with planned budgets.
- Identify categories exceeding their budget limits.
- Monitor remaining budget amounts.

### 4. Expense Analysis
- Calculate monthly income and expenses.
- Analyse savings and savings percentage.
- Generate category-wise expense summaries.
- Compare income and expenses over a six-month period.

### 5. Reports
- Preview monthly transaction records.
- Export transaction details in CSV format.
- Generate Excel reports.
- View monthly financial summaries.
- Export category-wise expense and budget details.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application interface |
| MySQL | Database management |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualisation |
| MySQL Connector | Python–MySQL connectivity |
| OpenPyXL | Excel report generation |

## Project Structure

```text
Personal_Expense_Tracker/
│
├── app.py
├── database.py
├── expense.py
├── budget.py
├── analysis.py
├── reports.py
│
├── database.sql
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── test_connection.py
├── test_transactions.py
├── test_crud.py
├── test_budget.py
├── test_analysis.py
├── test_reports.py
│
└── screenshots/
```

## Database Structure

The application uses MySQL with the following three tables:

| Table | Description |
|---|---|
| categories | Stores income and expense categories. |
| transactions | Stores income and expense transaction records. |
| budgets | Stores monthly category-wise budget details. |

## Installation and Setup

### Prerequisites

- Python
- MySQL Server
- MySQL Workbench (optional)
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/personal-expense-tracker-budget-analyzer.git
```

Navigate to the project directory:

```bash
cd personal-expense-tracker-budget-analyzer
```

### 2. Create a Virtual Environment

```bash
py -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project directory and add the following database configuration:

```ini
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=personal_expense_tracker
DB_PORT=3306
```

Replace `your_mysql_password` with your MySQL root password.

### 6. Create the Database

Open the `database.sql` file in MySQL Workbench and execute the script.

This creates the project database, required tables, and default income and expense categories.

### 7. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## Testing

The project includes individual test files to verify the functionality of different modules.

| Test File | Functionality Tested |
|---|---|
| test_connection.py | Database connectivity |
| test_transactions.py | Transaction insertion and retrieval |
| test_crud.py | Create, Read, Update and Delete operations |
| test_budget.py | Budget creation and retrieval |
| test_analysis.py | Financial calculations and expense analysis |
| test_reports.py | CSV and Excel report generation |

Run the tests from the project directory using Python.

## Security

- Database credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- SQL queries use parameterised statements.
- Input validation is applied to transaction and budget amounts.
- Git ignores sensitive configuration files and virtual environment folders.

## Future Enhancements

- User authentication and profile management.
- Recurring transaction management.
- PDF financial report generation.
- Automated budget notifications.
- Expense forecasting and predictive analysis.
- Cloud deployment.

## Conclusion

Personal Expense Tracker & Budget Analyzer provides a convenient approach to personal financial management. By combining transaction management, monthly budgeting, expense analysis, interactive visualisation, and report generation, the application helps users understand their spending patterns and manage their finances more effectively.
