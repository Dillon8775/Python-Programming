"""
presentation.py the main presentation file for the handling helpdesk data management
Created By: Dillon S.
Date: 12/1/26
"""

from csc221.proj1 import database_tier
from csc221.proj1.business_tier import Employee
from database_tier import *

def display_tasks(completed:bool):
    """
    Displays all tasks whether they have been completed or not.
    @return None
    """
    status = "yes" if completed else "no"
    cursor = get_cursor()
    cursor.execute(
        """
        SELECT DISTINCT Task.*
        FROM Task
        JOIN Assignment ON Task.task_id = Assignment.task_id
        WHERE Assignment.completed = ?
        """,
        (status,),
    )
    tasks = cursor.fetchall()

    get_connection().close()

    for task in tasks:
        print(task)

def display_all_tasks():
    """
    Displays all tasks from the database
    :return: None
    """
    cursor = get_cursor()
    cursor.execute(
        """
        SELECT * FROM Task
        """
    )
    tasks = cursor.fetchall()

    for task in tasks:
        print(task)

# Displays all employees
def display_all_employees():
    """
    Displays all employees from the database
    :return: None
    """
    cursor = get_cursor()
    cursor.execute(
        """
        SELECT * FROM Employee
        """
    )
    employees = cursor.fetchall()

    for data in employees:
        print(Employee(*data).__str__(), "\n")

# Displays all pending tasks for a specified employee
def display_tasks_for_employee(id:int):
    """
    Displays all pending tasks for an employee
    :param id: the employee id to check
    :return:
    """

    cursor = get_cursor()
    cursor.execute(
        """
        SELECT task_id FROM Assignment WHERE employee_id = ? AND completed = ?
        """,
        (id, "no")
    )
    task_ids = [row[0] for row in cursor.fetchall()]

    for task_id in task_ids:
        cursor.execute("SELECT * FROM Task WHERE task_id = ?", (task_id,))
        taskData = cursor.fetchone()
        if taskData:
            print(Task(*taskData).__str__(), "\n")

# Adds a new task
def add_task(id:int, customerName:str, jobDesc:str, priceCharged:float, estimatedHours:float) -> Task:
    """
    Creates and adds a new task to the database
    :param id: id for task
    :param customerName: assigned customer task
    :param jobDesc: job or task description
    :param priceCharged: the price charged for the task
    :param estimatedHours: estimated completion time for task
    :return: the task created
    """
    task: Task = Task(id, customerName, jobDesc, priceCharged, estimatedHours)

    cursor = get_cursor()
    cursor.execute(
        """INSERT INTO Task VALUES (?, ?, ?, ?, ?)""",
        (
            task.getId(),
            task.getCustomerName(),
            task.getJobDescription(),
            task.getPriceCharged(),
            task.getEstHours()
        )
    )

    commit_and_close()

    print(f"Created new {task.__str__()}")
    return task

# Adds a new assignment
def add_assignment(id:int, employeeId:int, taskId:int) -> Assignment:
    """
    Returns a newly created assignment and adds it to the database
    :param id: the id for the assignment
    :param employeeId: the assigned employee to complete the assignment
    :param taskId: the task id for the employee to complete
    :return: the new assignment
    """

    assignment:Assignment = Assignment(id, employeeId, taskId, "no")

    cursor = get_cursor()
    cursor.execute(
        """INSERT INTO Assignment VALUES (?, ?, ?, ?)""",
        (
            assignment.getId(),
            assignment.getEmployeeId(),
            assignment.getTaskId(),
            False
        )
    )

    commit_and_close()

    print(f"Created new {assignment.__str__()}")
    return assignment

# Set the status for an assignment
def set_assignment_status(id:int, completed:str) -> Assignment:
    """
    Sets the status for a specified assignment
    :param id: the assignment to modify
    :param completed: set whether the assignment is completed or not
    :return: the modified assignment
    """
    cursor = get_cursor()
    cursor.execute(
        "UPDATE Assignment SET completed = ? WHERE assignment_id = ?",
        (
            completed,
            id
        )
    )

    if cursor.rowcount == 0:
        commit_and_close()
        print(f"\n<!> Assignment with ID {id} does not exist.")

    commit_and_close()
    print(f"Changed assignment ID to {completed}.")

# Define main method
def main():
    database_tier.initialize_database()

    while True:
        print("\n===== Help Desk =====")
        print("1. Display Tasks (all / complete / incomplete / for employee")
        print("2. Display All Employees")
        print("3. Add New Task")
        print("4. Add New Assignment")
        print("5. Change Assignment Status")

        choice = int(input("Select an option (1-5): "))

        try:
            match choice:
                case 1:
                    print("\n=== Task Helper ===")
                    print("1. Display Completed Tasks")
                    print("2. Display Incomplete Tasks")
                    print("3. Display Tasks for Employee")
                    print("4. Display All Tasks")

                    taskChoice = int(input("Select an option (1-4): "))

                    match taskChoice:
                        case 1:
                            print("\n=== Completed Tasks ===")
                            display_tasks(True)
                        case 2:
                            print("\n=== Incomplete Tasks ===")
                            display_tasks(False)
                        case 3:
                            employeeId = int(input("Enter employee ID: "))
                            print(f"\n=== Tasks for Employee {employeeId} ===")
                            display_tasks_for_employee(employeeId)
                        case 4:
                            print("\n=== All Tasks ===")
                            display_all_tasks()
                case 2:
                    print("\n=== All Employees ===")
                    display_all_employees()
                case 3:
                    taskId = int(input("Enter new task ID: "))
                    customerName = input("Enter customer name: ")
                    jobDesc = input("Enter job description: ")
                    priceCharged = float(input("Enter task price charge: "))
                    estHours = float(input("Enter estimated hours until completion for task: "))

                    try:
                        task = add_task(taskId, customerName, jobDesc, priceCharged, estHours)
                        print(f"\n---> Added new {task.__str__()}")
                    except db.IntegrityError:
                        print("\n <!> A task with that ID already exists!")
                case 4:
                    assignmentId = int(input("Enter new assignment ID: "))
                    employeeId = int(input("Enter employee ID for assignment: "))
                    taskId = int(input("Enter task ID for assignment: "))

                    try:
                        assignment = add_assignment(assignmentId, employeeId, taskId)
                        print(f"\n---> Added new {assignment.__str__()}")
                    except db.IntegrityError:
                        print("\n<!> An assignment with that ID already exists!")
                case 5:
                    assignmentId = int(input("Enter assignment status to change: "))
                    completed = input("Completed? (y/n)").lower()

                    if completed not in ("yes" or "no"):
                        print("\n<!> Please enter yes or no for completed status!")
                        continue

                    try:
                        set_assignment_status(assignmentId, completed)
                    except db.OperationalError:
                        print("\n<!> Assignment with that ID doesn't exist!")
        except ValueError:
            print("\n <!> ERROR: Please enter a valid input!")

# Run main method
if __name__ == "__main__":
    main()