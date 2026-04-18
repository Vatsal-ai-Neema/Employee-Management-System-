import mysql.connector
from tkinter import *
from tkinter import messagebox

# 1. Database Connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",      # My MySQL username
        password="vatsal@1207", # My MySQL password
        database="OfficeDB"
    )

# 2. Functional Logic
def add_employee():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = "INSERT INTO employees (id, name, position, salary) VALUES (%s, %s, %s, %s)"
        values = (ent_id.get(), ent_name.get(), ent_pos.get(), ent_sal.get())
        cursor.execute(query, values)
        conn.commit()
        messagebox.showinfo("Success", "Employee Added!")
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def remove_employee():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM employees WHERE id = %s"
        cursor.execute(query, (ent_id.get(),))
        conn.commit()
        messagebox.showinfo("Success", "Employee Removed!")
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def promote_employee():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        # Logic: Update position and give a 10% raise
        query = "UPDATE employees SET position = %s, salary = salary * 1.1 WHERE id = %s"
        cursor.execute(query, (ent_pos.get(), ent_id.get()))
        conn.commit()
        messagebox.showinfo("Success", "Employee Promoted!")
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def display_employees():
    display_win = Toplevel(root)
    display_win.title("Employee Records")
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    
    for i, row in enumerate(rows):
        Label(display_win, text=f"ID: {row[0]} | Name: {row[1]} | Post: {row[2]} | Salary: {row[3]}").pack()
    conn.close()

# 3. GUI Setup (Tkinter)
root = Tk()
root.title("Employee Management System")
root.geometry("400x400")

# Input Fields
Label(root, text="Employee ID").pack()
ent_id = Entry(root); ent_id.pack()

Label(root, text="Name").pack()
ent_name = Entry(root); ent_name.pack()

Label(root, text="Position").pack()
ent_pos = Entry(root); ent_pos.pack()

Label(root, text="Salary").pack()
ent_sal = Entry(root); ent_sal.pack()

# Buttons
Button(root, text="Add Employee", command=add_employee, bg="green", fg="white").pack(pady=5)
Button(root, text="Remove (by ID)", command=remove_employee, bg="red", fg="white").pack(pady=5)
Button(root, text="Promote (Update Position/Salary)", command=promote_employee, bg="blue", fg="white").pack(pady=5)
Button(root, text="Display All", command=display_employees).pack(pady=5)

root.mainloop()