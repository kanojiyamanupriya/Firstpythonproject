from flask import Flask, render_template, request, flash, redirect, url_for
from database.db import database

app = Flask(__name__)
app.secret_key = "supersecret"


# ------------------ Home Page ------------------
@app.route("/")
def home():
    return render_template("index.html")


# ------------------ Add Expense ------------------
@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":

        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        expense_date = request.form["expense_date"]

        cursor_obj = database.cursor()

        query = """INSERT INTO expenses(amount, category, description, expense_date)VALUES (%s, %s, %s, %s)"""

        values = (amount, category, description, expense_date)

        cursor_obj.execute(query, values)

        database.commit()

        print(cursor_obj.rowcount, "Expense inserted successfully!")

        flash("Expense added successfully!", "success")

        return redirect(url_for("add_expense"))

    return render_template("Add_expenses.html")




# ------------------ View Expense ------------------
# ------------------ View Expenses ------------------
@app.route("/view_expenses")
def view_expenses():

    cursor_obj = database.cursor()

    category = request.args.get("category")
    expense_date = request.args.get("expense_date")

    query = "SELECT * FROM expenses"
    values = []

    if category and expense_date:

        query += " WHERE category=%s AND expense_date=%s"
        values = [category, expense_date]

    elif category:

        query += " WHERE category=%s"
        values = [category]

    elif expense_date:

        query += " WHERE expense_date=%s"
        values = [expense_date]

    cursor_obj.execute(query, values)

    expenses = cursor_obj.fetchall()

    return render_template(
        "view_expenses.html",
        expenses=expenses
    )



# ------------------ EDIT Expenses ------------------
@app.route("/edit-expense/<int:id>", methods=["GET", "POST"])
def edit_expense(id):

    cursor_obj = database.cursor()

    cursor_obj.execute(
        "SELECT * FROM expenses WHERE id = %s", (id,) )

    expense = cursor_obj.fetchone()

    return render_template(
        "edit_expenses.html",expense=expense )



# ------------------ UPDATE Expenses ------------------
@app.route('/update-expense/<int:id>', methods=['POST'])
def update_expense(id):

        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        expense_date = request.form["expense_date"]

        cursor_obj = database.cursor()

        cursor_obj.execute("""
        UPDATE expenses SET amount=%s, category=%s, description=%s, expense_date=%s WHERE id=%s
    """, (amount,category,description,expense_date,id))

        print(cursor_obj.rowcount, "details updated")
        database.commit()


        return redirect(url_for("view_expenses"))

@app.route('/delete-expenses/<int:id>')
def delete_expense(id):
    cursor_obj = database.cursor()
    cursor_obj.execute("DELETE FROM expenses WHERE id=%s", (id,))
    database.commit()
    cursor_obj.close()
    flash("Expense deleted successfully!", "success")
    return redirect(url_for("view_expenses"))




if __name__ == "__main__":
    app.run(debug=True)