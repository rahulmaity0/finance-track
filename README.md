# FinanceTrack 💰

A comprehensive personal finance management application built with Django. Track your income, expenses, manage budgets, and view detailed financial reports.

## Features ✨

- **User Authentication**: Secure registration, login, and profile management
- **Transaction Management**: Create, track, and categorize income and expenses
- **Account Management**: Support for multiple account types (bank, cash, credit cards, etc.)
- **Budget Tracking**: Set monthly/yearly budgets with spending alerts
- **Financial Reports**: Income/expense analysis, category breakdown, and 6-month trends
- **Recurring Transactions**: Support for recurring income and expense entries
- **File Attachments**: Upload receipts and attachments to transactions
- **Responsive Design**: Built with Bootstrap 5 for mobile-friendly interface

## Tech Stack 🛠

- **Backend**: Django 6.0.1
- **Database**: SQLite (development), can be configured for PostgreSQL/MySQL
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Forms**: Django Crispy Forms
- **Filtering**: Django Filters

## Installation 📦

### Prerequisites
- Python 3.9+
- pip (Python package manager)

### Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/financetrack.git
cd financetrack
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Apply migrations**
```bash
python manage.py migrate
```

5. **Create superuser (admin)**
```bash
python manage.py createsuperuser
```

6. **Run development server**
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## Project Structure 📁

```
financetrack/
├── accounts/          # User authentication & profile
├── transactions/      # Income, expenses, accounts, categories
├── budgets/          # Budget management & tracking
├── reports/          # Financial reports & analytics
├── config/           # Django project settings
├── templates/        # HTML templates
├── static/           # CSS, JavaScript, images
├── manage.py         # Django management script
└── db.sqlite3        # SQLite database (development)
```

## Usage 🚀

### Register & Login
1. Click "Register" to create a new account
2. Fill in your details and create a password
3. Log in with your credentials

### Add Accounts
1. Navigate to Transactions → Accounts
2. Click "Add Account"
3. Enter account details (name, type, balance, currency)

### Create Categories
1. Go to Transactions → Categories
2. Click "Add Category"
3. Set category name, type (Income/Expense), and color

### Track Transactions
1. Click "Add Transaction" on the dashboard
2. Select transaction type, account, and category
3. Enter amount, date, and description
4. Optionally upload receipt

### Set Budgets
1. Navigate to Budgets
2. Click "Create Budget"
3. Set category, amount, period, and alert threshold
4. View real-time progress on budget page

### View Reports
1. Go to Reports
2. Filter by date range
3. View income/expense breakdown and 6-month trends

## Admin Panel 👨‍💼

Access Django admin at `http://127.0.0.1:8000/admin/`

Create a superuser to access:
```bash
python manage.py createsuperuser
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/register/` | GET/POST | User registration |
| `/login/` | GET/POST | User login |
| `/profile/` | GET/POST | User profile |
| `/transactions/` | GET | List transactions |
| `/transactions/add/` | GET/POST | Create transaction |
| `/transactions/<id>/edit/` | GET/POST | Update transaction |
| `/transactions/<id>/delete/` | GET/POST | Delete transaction |
| `/transactions/accounts/` | GET | List accounts |
| `/transactions/accounts/add/` | GET/POST | Create account |
| `/budgets/` | GET | List budgets |
| `/budgets/add/` | GET/POST | Create budget |
| `/reports/` | GET | View reports |

## Key Models 📊

### User
- Custom user model with profile picture, phone, DOB, currency preference

### Account
- Name, type, balance, currency, active status

### Category
- Name, type (Income/Expense), icon, color

### Transaction
- Amount, date, type, recurring options, receipt attachment

### Budget
- Category, amount, period, alert threshold, progress tracking

## Future Enhancements 🔮

- [ ] Multi-currency support with exchange rates
- [ ] Data export (CSV, PDF)
- [ ] Mobile app
- [ ] Budget notifications/emails
- [ ] Investment tracking
- [ ] Loan/EMI management
- [ ] Receipt OCR
- [ ] AI-powered spending insights

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

## License 📄

This project is open source and available under the MIT License.

## Author 👨‍💻

Created as a portfolio project to demonstrate Django development skills.

## Support 💬

For issues or questions, please open an issue on GitHub.

---

**Happy tracking!** 💸✨
