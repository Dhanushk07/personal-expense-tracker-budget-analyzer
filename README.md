

\# Personal Expense Tracker \& Budget Analyzer



\## Project Overview



Personal Expense Tracker \& Budget Analyzer is a Python-based web application designed to help users manage their personal finances.



The application allows users to record income and expenses, create monthly budgets, analyse spending patterns and generate financial reports.



It provides an interactive dashboard that displays financial summaries, category-wise expenses, savings and budget utilisation.



\## Features



\### 1. Dashboard

\- View total monthly income.

\- View total monthly expenses.

\- Calculate savings and savings rate.

\- Visualise financial information through charts.

\- View recent transactions.

\- Monitor budget utilisation.



\### 2. Transaction Management

\- Add income and expense records.

\- View transaction history.

\- Edit existing transactions.

\- Delete transactions.

\- Categorise transactions.



\### 3. Budget Management

\- Set monthly category-wise budgets.

\- Update existing budgets.

\- View actual expenses against planned budgets.

\- Identify overspending.

\- Monitor remaining budget.



\### 4. Expense Analysis

\- Calculate monthly income and expenses.

\- Analyse savings.

\- Generate category-wise expense summaries.

\- Compare income and expenses over six months.



\### 5. Reports

\- Preview monthly transactions.

\- Download transaction details as CSV.

\- Generate Excel reports.

\- View monthly financial summaries.

\- Export budget and category-wise spending details.



\## Technologies Used



| Technology | Purpose |

|---|---|

| Python | Application development |

| Streamlit | Web interface |

| MySQL | Database management |

| Pandas | Data processing |

| Plotly | Data visualisation |

| MySQL Connector | Python-MySQL connectivity |

| OpenPyXL | Excel report generation |



\## Project Structure



Personal\_Expense\_Tracker/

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

├── .env

├── .gitignore

│

├── test\_connection.py

├── test\_transactions.py

├── test\_crud.py

├── test\_budget.py

├── test\_analysis.py

├── test\_reports.py

│

└── screenshots/



\## Database Structure



The application uses MySQL with three primary tables:



1\. categories – Stores income and expense categories.

2\. transactions – Stores financial transactions.

3\. budgets – Stores monthly category-wise budgets.



\## Installation and Setup



\### Prerequisites



\- Python

\- MySQL Server

\- MySQL Workbench (optional)

\- pip



\### 1. Clone the repository



git clone <your-github-repository-url>



cd Personal\_Expense\_Tracker



\### 2. Create a virtual environment



py -m venv .venv



\### 3. Activate the environment



Windows PowerShell:



.\\.venv\\Scripts\\Activate.ps1



\### 4. Install dependencies



pip install -r requirements.txt



\### 5. Configure environment variables



Create a .env file in the project directory.



Add the following:



DB\_HOST=localhost

DB\_USER=root

DB\_PASSWORD=your\_mysql\_password

DB\_NAME=personal\_expense\_tracker

DB\_PORT=3306



Replace the password with your own MySQL password.



\### 6. Create the database



Open database.sql in MySQL Workbench and execute the script.



This creates the database, tables and default categories.



\### 7. Run the application



streamlit run app.py



The application will open in your browser at:



http://localhost:8501



\## Testing



The project includes separate test files for:



\- Database connectivity

\- Transaction operations

\- CRUD functionality

\- Budget management

\- Expense analysis

\- Report generation



Run the tests using Python from the project directory.



\## Security



\- Database credentials are maintained in environment variables.

\- The .env file is excluded from Git.

\- SQL operations use parameterised queries.

\- Input validation is applied to financial amounts.



\## Future Enhancements



\- User authentication and profile management.

\- Recurring transactions.

\- PDF financial reports.

\- Automated budget notifications.

\- Expense forecasting.

\- Cloud deployment.



\## Conclusion



The Personal Expense Tracker \& Budget Analyzer provides a simple way to manage personal finances through transaction management, budget monitoring, expense analysis and financial reporting.



