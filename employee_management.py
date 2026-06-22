import pymysql

# ================= DATABASE CONNECTION =================

con = pymysql.connect(
    host="localhost",
    user="root",
    password="harini",      # Change according to your MySQL password
    database="employee_db"
)

cur = con.cursor()

# ================= LOGIN DETAILS =================

ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

EMP_USER = "employee"
EMP_PASS = "emp123"

# ==================================================
# EMPLOYEE TABLE CRUD
# ==================================================

def add_employee():
    eid = int(input("Enter Employee ID : "))
    phno = input("Enter Phone No : ")
    name = input("Enter Name : ")
    dept = input("Enter Department : ")
    exp = int(input("Enter Experience : "))

    sql = """
    INSERT INTO employee
    VALUES(%s,%s,%s,%s,%s)
    """

    try:
        cur.execute(sql,(eid,phno,name,dept,exp))
        con.commit()
        print("Employee Added Successfully")
    except Exception as e:
        print("Error :",e)


def view_employees():

    cur.execute("SELECT * FROM employee")
    rows = cur.fetchall()

    print("\n---------- EMPLOYEE DETAILS ----------")
    print("EID\tPHONE\t\tNAME\tDEPT\tEXP")

    for row in rows:
        print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}")


def update_employee():

    eid = int(input("Enter Employee ID : "))

    phno = input("Enter New Phone : ")
    name = input("Enter New Name : ")
    dept = input("Enter New Department : ")
    exp = int(input("Enter New Experience : "))

    sql = """
    UPDATE employee
    SET phno=%s,name=%s,dept=%s,experience=%s
    WHERE eid=%s
    """

    cur.execute(sql,(phno,name,dept,exp,eid))
    con.commit()

    if cur.rowcount > 0:
        print("Employee Updated Successfully")
    else:
        print("Employee Not Found")


def delete_employee():

    eid = int(input("Enter Employee ID : "))

    cur.execute("DELETE FROM salary WHERE eid=%s",(eid,))
    cur.execute("DELETE FROM employee WHERE eid=%s",(eid,))
    con.commit()

    if cur.rowcount > 0:
        print("Employee Deleted Successfully")
    else:
        print("Employee Not Found")


# ==================================================
# SALARY TABLE CRUD
# ==================================================

def add_salary():

    eid = int(input("Enter Employee ID : "))
    basic = float(input("Enter Basic Salary : "))
    lop = float(input("Enter LOP Amount : "))

    total = basic - lop

    sql = """
    INSERT INTO salary
    VALUES(%s,%s,%s,%s)
    """

    try:
        cur.execute(sql,(eid,basic,lop,total))
        con.commit()
        print("Salary Added Successfully")
    except Exception as e:
        print("Error :",e)


def view_salary():

    cur.execute("SELECT * FROM salary")
    rows = cur.fetchall()

    print("\n---------- SALARY DETAILS ----------")
    print("EID\tBASIC\tLOP\tTOTAL")

    for row in rows:
        print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}")


def update_salary():

    eid = int(input("Enter Employee ID : "))

    basic = float(input("Enter New Basic Salary : "))
    lop = float(input("Enter New LOP Amount : "))

    total = basic - lop

    sql = """
    UPDATE salary
    SET basic=%s,lop=%s,total=%s
    WHERE eid=%s
    """

    cur.execute(sql,(basic,lop,total,eid))
    con.commit()

    if cur.rowcount > 0:
        print("Salary Updated Successfully")
    else:
        print("Employee Salary Not Found")


def delete_salary():

    eid = int(input("Enter Employee ID : "))

    cur.execute("DELETE FROM salary WHERE eid=%s",(eid,))
    con.commit()

    if cur.rowcount > 0:
        print("Salary Deleted Successfully")
    else:
        print("Salary Record Not Found")


# ==================================================
# EMPLOYEE USER VIEW
# ==================================================

def employee_view_menu():

    while True:

        print("\n===== EMPLOYEE MENU =====")
        print("1. View Employee Details")
        print("2. View Salary Details")
        print("3. Logout")

        choice = input("Enter Choice : ")

        if choice == "1":
            view_employees()

        elif choice == "2":
            view_salary()

        elif choice == "3":
            break

        else:
            print("Invalid Choice")


# ==================================================
# ADMIN MENU
# ==================================================

def admin_menu():

    while True:

        print("\n========= ADMIN MENU =========")

        print("1. Add Employee")
        print("2. View Employee")
        print("3. Update Employee")
        print("4. Delete Employee")

        print("5. Add Salary")
        print("6. View Salary")
        print("7. Update Salary")
        print("8. Delete Salary")

        print("9. Logout")

        choice = input("Enter Choice : ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            add_salary()

        elif choice == "6":
            view_salary()

        elif choice == "7":
            update_salary()

        elif choice == "8":
            delete_salary()

        elif choice == "9":
            break

        else:
            print("Invalid Choice")


# ==================================================
# MAIN LOGIN SYSTEM
# ==================================================

while True:

    print("\n===================================")
    print(" EMPLOYEE MANAGEMENT SYSTEM ")
    print("===================================")

    print("1. Admin Login")
    print("2. Employee Login")
    print("3. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        username = input("Username : ")
        password = input("Password : ")

        if username == ADMIN_USER and password == ADMIN_PASS:
            print("Admin Login Successful")
            admin_menu()
        else:
            print("Invalid Admin Credentials")

    elif choice == "2":

        username = input("Username : ")
        password = input("Password : ")

        if username == EMP_USER and password == EMP_PASS:
            print("Employee Login Successful")
            employee_view_menu()
        else:
            print("Invalid Employee Credentials")

    elif choice == "3":
        print("Application Closed")
        break

    else:
        print("Invalid Choice")

con.close()