class Employee:
    """
    Defines an employee, with a specified identifier, name, number and email
    """

    def __init__(self, id:int, first_name:str, last_name:str, phone_number:str, email:str):
        self.__id = id
        self.__firstName = first_name
        self.__lastName = last_name
        self.__phoneNumber = phone_number
        self.__email = email

    def __str__(self) -> str:
        return f"Employee {self.__id}:\nName: {self.__firstName} {self.__lastName}\n{self.__phoneNumber}\n{self.__email}"

    def getId(self):
        return self.__id

    def getFirstName(self):
        return self.__firstName

    def getLastName(self):
        return self.__lastName

    def getPhoneNumber(self):
        return self.__phoneNumber

    def getEmail(self):
        return self.__email

    def setId(self, id):
        self.__id = id

    def setFirstName(self, firstName):
        self.__firstName = firstName

    def setLastName(self, lastName):
        self.__lastName = lastName

    def setPhoneNumber(self, phoneNumber):
        self.__phoneNumber = phoneNumber

    def setEmail(self, email):
        self.__email = email

class Task:
    """
    Defines a task for an employee, with a specified identifier, name, and description
    """

    def __init__(self, id:int, customerName:str, jobDescription:str, priceCharged:float, estHours:float):
        self.__id = id
        self.__customerName = customerName
        self.__jobDescription = jobDescription
        self.__priceCharged = priceCharged
        self.__estHours = estHours

    def __str__(self) -> str:
        return f"Task {self.__id}:\nAssigned to Customer: {self.__customerName}\n{self.__jobDescription}\nCharge: {self.__priceCharged}\nEstimated Hours to Complete: {self.__estHours}"

    def getId(self):
        return self.__id

    def getCustomerName(self):
        return self.__customerName

    def getJobDescription(self):
        return self.__jobDescription

    def getPriceCharged(self):
        return self.__priceCharged

    def getEstHours(self):
        return self.__estHours

    def setId(self, id):
        self.__id = id

    def setCustomerName(self, customerName):
        self.__customerName = customerName

    def setJobDescription(self, jobDescription):
        self.__jobDescription = jobDescription

    def setPriceCharged(self, priceCharged):
        self.__priceCharged = priceCharged

    def setEstHours(self, estHours):
        self.__estHours = estHours

class Assignment:
    """
    Defines an assignment for an employee, with a specified identifier, employee id, task id and completed or not
    """

    def __init__(self, id:int, employeeId:int, taskId:int, completed:str):
        self.__id = id
        self.__employeeId = employeeId
        self.__taskId = taskId
        self.__completed = completed

    def __str__(self) -> str:
        return f"Assignment {self.__id}:\nAssigned to Employee #: {self.__employeeId}\nTask ID: {self.__taskId}\nCompleted? {self.__completed}"

    def getId(self):
        return self.__id

    def getEmployeeId(self):
        return self.__employeeId

    def getTaskId(self):
        return self.__taskId

    def isCompleted(self):
        return self.__completed

    def setId(self, id):
        self.__id = id

    def setEmployeeId(self, employeeId):
        self.__employeeId = employeeId

    def setTaskId(self, taskId):
        self.__taskId = taskId

    def setCompleted(self, completed):
        self.__completed = completed