"""
presentation.py the main presentation file for the handling helpdesk data management
Created By: Dillon S.
Date: 12/1/26
"""

from csc221.proj1 import database_tier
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

    for employee in employees:
        print(employee)

# Displays all pending tasks for a specified employee
def display_tasks_for_employee(id:int):
    """
    Displays all pending tasks for an employee
    :param id: the employee id to check
    :return:
    """

    cursor = get_cursor()
    try:
        cursor.execute(
            """
            SELECT task_id FROM Assignment WHERE employee_id = ? AND completed = ?
            """,
            (id, "no")
        )
        task_ids = [row[0] for row in cursor.fetchall()]

        for task_id in task_ids:
            cursor.execute("SELECT * FROM Task WHERE task_id = ?", (task_id,))
            task = cursor.fetchone()
            if task:
                print(task)
    except db.Error:
        print("Employee does not exist.")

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
        """INSERT INTO Assignment VALUES (?, ?, ?)""",
        (
            assignment.getId(),
            assignment.getEmployeeId(),
            assignment.getTaskId(),
        )
    )

    commit_and_close()

    print(f"Created new {assignment.__str__()}")
    return assignment

# Set the status for an assignment
def set_assignment_status(id:int, completed:bool) -> Assignment:
    """
    Sets the status for a specified assignment
    :param id: the assignment to modify
    :param completed: set whether the assignment is completed or not
    :return: the modified assignment
    """
    cursor = get_cursor()
    cursor.execute(
        "UPDATE Assignment SET completed = ? WHERE id = ?",
        (
            completed,
            id
        )
    )

    commit_and_close()

# Define main method
def main():
    database_tier.initialize_database()

# Run main method
if __name__ == "__main__":
    main()