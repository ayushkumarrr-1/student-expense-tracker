#  Student Expense Tracker

A simple and beginner-friendly **Student Expense Tracker** built with Python. This project helps students record, manage, and analyze their daily expenses directly from the command line.

>  This is my first Python project, created to practice Python fundamentals such as lists, dictionaries, loops, conditional statements, functions, user input, and basic data processing.

##  Features

*  **Add Expenses** — Record an expense with a title, amount, category, and description.
*  **View All Expenses** — Display all recorded expenses.
*  **Search by Category** — Find expenses belonging to a specific category.
*  **Category-wise Spending** — Calculate total spending for a selected category.
*  **Highest Expense** — Find the expense with the highest amount.
*  **Lowest Expense** — Find the expense with the lowest amount.
*  **Delete Expense** — Delete an expense using its ID.
*  **Budget Summary** — Calculate total expenses and remaining budget.
*  **Exit** — Safely exit the application.

##  Technologies Used

* **Python 3**
* Python Lists
* Python Dictionaries
* Loops & Conditional Statements
* User Input & Command-Line Interface
* Basic Data Processing

##  Project Structure

```text
student-expense-tracker/
│
├── student_expense_tracker/
│   └── expense_tracker.py
│
└── README.md
```

##  Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/ayushkumarrr-1/student-expense-tracker.git
```

### 2. Navigate to the Project Directory

```bash
cd student-expense-tracker
```

### 3. Run the Program

```bash
python student_expense_tracker/expense_tracker.py
```

If your system uses `python3`, run:

```bash
python3 student_expense_tracker/expense_tracker.py
```

##  How to Use

After starting the application, you will be asked to enter your name and will then see the main menu:

```text
=============================================
 STUDENT EXPENSE TRACKER
=============================================

1. add your expense
2. view all expenses
3. search an expense by category
4. category wise spending
5. highest expense
6. lowest expense
7. delete expense
8. view budget summary
9. exit
```

### Adding an Expense

Select option `1` and enter:

* Expense title
* Amount
* Category
* Description

Example:

```text
Expense title: College Canteen
Amount: 150
category: food
description: Lunch and snacks
```

### Viewing Expenses

Select option `2` to display all expenses currently recorded.

### Searching by Category

Select option `3` and enter a category such as:

```text
food
travel
education
shopping
health
other
```

### Checking Category Spending

Option `4` calculates the total amount spent in a particular category.

### Finding Highest & Lowest Expenses

* Option `5` displays the highest expense.
* Option `6` displays the lowest expense.

### Deleting an Expense

Select option `7` and enter the expense ID you want to remove.

### Budget Summary

Select option `8` to calculate:

```text
Total Expenses = Monthly Spending
Remaining Budget = Monthly Budget - Total Expenses
```

##  Example

```text
STUDENT EXPENSE TRACKER

Enter your name: Ayush

1. Add your expense
2. View all expenses
3. Search an expense by category
4. Category wise spending
5. Highest expense
6. Lowest expense
7. Delete expense
8. View budget summary
9. Exit
```

After adding expenses, the program can help you understand where your money is being spent and how much of your budget remains.

##  Project Goals

The main goal of this project is to create a simple application for managing student expenses while practicing fundamental Python programming concepts.

This project demonstrates:

* Working with lists and dictionaries
* Taking and validating user input
* Using loops and conditions
* Searching and filtering data
* Finding minimum and maximum values
* Performing calculations
* Building a menu-driven CLI application

##  Future Improvements

Some features that could be added in future versions:

*  Save expenses permanently using a JSON file or database
*  Add dates to expenses
*  Edit existing expenses
*  Add spending charts and visualizations
*  Add user accounts
*  Add weekly and monthly reports
*  Add spending recommendations
*  Create a graphical user interface
*  Convert the application into a web application
*  Create a mobile version

##  Contributing

Contributions and suggestions are welcome!

If you would like to improve this project:

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature/improvement
```

3. Make your changes.
4. Commit your changes.

```bash
git commit -m "Add new feature"
```

5. Push the branch.

```bash
git push origin feature/improvement
```

6. Open a Pull Request.

##  License

This project is currently intended as a learning project. If you plan to distribute or reuse it, consider adding an appropriate open-source license such as the MIT License.

##  Author

**Ayush Kumar**

GitHub: [@ayushkumarrr-1](https://github.com/ayushkumarrr-1)

---

## If you find this project useful, consider giving the repository a star!

**Made with love and Python **
