class Employee:

    def __init__(self, id:int, firstName:int, lastName:int, phoneNumber:str, email:str):
        self.__id = id
        self.__firstName = firstName
        self.__lastName = lastName
        self.__phoneNumber = phoneNumber
        self.__email = email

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

    pass

class Task:

    def __init(self, id:int, customerName:str, jobDescription:str, priceCharged:float, estHours:int):
        self.__id = id
        self.__customerName = customerName
        self.__jobDescription = jobDescription
        self.__priceCharged = priceCharged
        self.__estHours = estHours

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

    def __init__(self, id:int, employeeId:int, taskId:int, completed:bool):
        self.__id = id
        self.__employeeId = employeeId
        self.__taskId = taskId
        self.__completed = completed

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