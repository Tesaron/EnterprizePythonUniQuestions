#ITEPA3-11 Assignment Question 3.3

'''
Author : Marcelle Prinsloo 9412295097081

EduTech Solutions is upgrading its student management system by transitioning from a monolithic
to a microservices architecture. The company wants to ensure that individual components, such as
student registration, course management, and grading, run independently while maintaining
seamless communication.
As a software engineer, you are tasked with designing and implementing a console-based
microservice for managing student data. This microservice should allow users to add students,
retrieve student details, and list all registered students. Additionally, it should incorporate logging
for tracking activities and be capable of running independently in a microservices environment.
Your implementation should demonstrate how a microservices-based console application can
operate without a centralized mon

Develop a Python-based console microservice that allows users to:
*Add students (with unique IDs, names, and courses).
*Retrieve student details using their ID.
*List all registered students.
*Implement logging to track operations, ensuring the microservice runs
independently in the console.


'''

import csv
import os
import sys
from pathlib import Path
from queue import Queue


#students Object
class student_:
    def __init__(self, studentid,name,course1,course2,course3,course4):
        self.StudentID = studentid
        self.StudentName = name
        self.Student_Course1 = course1
        self.Student_Course2 = course2
        self.Student_Course3 = course3
        self.Student_Course4 = course4
        
    def printStudent(self):
        print("Student found: ")
        print("Student ID: "+self.StudentID)
        print("Student Name: "+self.StudentName)
        print("Courses:")
        print("1: "+self.Student_Course1)
        print("2: "+self.Student_Course2)
        print("3: "+self.Student_Course3)
        print("4: "+self.Student_Course4)
        

class LogEntry_:
    def __init__(self,entry):
        self.LogEntry = entry
        
class AppLog_(LogEntry_):
    
    dirname = os.path.dirname(os.path.abspath(__file__))
    applogfile = os.path.join(dirname, 'applog.csv')
    
    def __init__(self,logentries= None):
        if logentries is None:
            self.Log_Entries = []
        else:
            self.Log_Entries = logentries
        print("Applog Loaded: Service running")
            
    def addLogEntry(self,LogEntry_):
        self.Log_Entries.append(LogEntry_)

    def viewLogEntries(self):
        indx = 1
        for entry in self.Log_Entries:
            print(entry)
            indx +=1
            
     #read students from student list   
    def readLogEntries_File(self):
        path = AppLog_.applogfile  
        my_file = Path(path)
        if my_file.is_file()==True:
                   
            with open (path, 'r') as readfile:
                csv_reader = csv.reader(readfile)    
                for line in csv_reader:
                    temp = list(line)
                    entry = temp[0]
                    p = AppLog_(temp[0])
                    self.addLogEntry(p)

        #print studentsList to file
    def printLogEntries_File(self):
        #string builder to ensure file creation is in same directory as the .py file -  Cleaner execution
        path = AppLog_.applogfile
        if(len(self.Log_Entries)>0):
            my_file = Path(path)
            with open (path, 'w',newline='') as newFile:
                csv_writer = csv.writer(newFile,delimiter=',')
                for p in self.Log_Entries:
                    tempList = [AppLog_]
                    csv_writer.writerow(tempList)
        else:
            print("No Students in list")
    
        
            
    
#studentDB microservice/ Data layers
class studentDB_(student_):
    
    dirname = os.path.dirname(os.path.abspath(__file__))
    studentsDB_file = os.path.join(dirname, 'studentsDB_file.csv')
      
    def __init__(self,studentDB= None):
        if studentDB is None:
            self.Students_DB = []
        else:
            self.Students_DB = studentDB
        print("Student DB Loaded: Service running")
            
    def addStudent(self,student_):
        if student_ not in self.Students_DB:
            self.Students_DB.append(student_)
            
    def viewStudentList(self):
        indx = 1
        for student in self.Students_DB:
            print(f'[{indx}] : ',student.StudentName)
            indx +=1
    
    def viewStudent_ByID(self,studentid):
        studentFound = None
        
        for student in self.Students_DB:
            if student.StudentID == studentid:
                studentFound = student
                student_.printStudent(studentFound)
                print("\n")
            else:
                print("No student found \n")

         
         #read students from student list   
    def readStudentList_File(self):
        path = studentDB_.studentsDB_file  
        my_file = Path(path)
        if my_file.is_file()==True:
                   
            with open (path, 'r') as readfile:
                csv_reader = csv.reader(readfile)    
                for line in csv_reader:
                    temp = list(line)
                    StudentID = temp[0]
                    StudentName = temp[1]
                    Student_Course1 = temp [2]
                    Student_Course2 = temp[3]
                    Student_Course3 = temp[4]
                    Student_Course4 = temp[5]
                    p = student_(temp[0],temp[1],temp[2],temp[3],temp[4],temp[5])
                    self.addStudent(p)

        #print studentsList to file
    def printStudentList_File(self):
        #string builder to ensure file creation is in same directory as the .py file -  Cleaner execution
        path = studentDB_.studentsDB_file
        if(len(self.Students_DB)>0):
            my_file = Path(path)
            with open (path, 'w',newline='') as newFile:
                csv_writer = csv.writer(newFile,delimiter=',')
                for p in self.Students_DB:
                    tempList = [p.StudentID, p.StudentName,p.Student_Course1,p.Student_Course2,p.Student_Course3,p.Student_Course4]
                    csv_writer.writerow(tempList)
        else:
            print("No Students in waiting list")
            
            
#menu class/ Presentation layer
sngline = "-----------------------------------------------------------------\n"
dblline = "\n=================================================================\n"    
class Menu():
    
    #instantiate the student list object
    StudentList = studentDB_()
    StudentList.readStudentList_File()
    
    #instantiate the applog object
    Applog = AppLog_()
    Applog.readLogEntries_File()
    
    def Main():     
        
        print(dblline)
        print("EduTech Solutions - Student management application")
        print(dblline)
        print("Please select one of the following options: ")
        print(sngline)

        print("1.   Add Student")
        print("2.   Search Student by ID")
        print("3.   List all students")
        print("4.   Print app log")
        print("q.   Quit")
        print(sngline)

        inp = input("Please select your option ->   ")
        
        if(inp == '1'):
            Menu.AddStudent() 
        
        elif(inp == '2'):
            Menu.SearchStudent()
        
        elif(inp == '3'):
            Menu.ListStudents()
        
        elif(inp == '4'):
            Menu.PrintAppLog()
        
        elif (inp == 'q'):
            conf = input ("Are you sure you wish to exit? y/n ->  ")
            if (conf == 'y'):
                Menu.StudentList.printStudentList_File()
                Menu.Applog.printLogEntries_File()
                
                sys.exit()
                
            elif (conf =='n'):
                Menu.Main()
            else:
                print("Please choose a valid option\n")
        
        else:
            print("Please choose a valid option\n")
            
    #option 1
    def AddStudent():
        print(dblline)
        print("Add new student")
        print(dblline)
        
        while True:
            inp = input("Would you like to add another student y/n? ->   ")
            
            if inp == 'y':
                
                student_id = input("Please enter student id: -> ")
                student_name = input("Please enter student name: ->")
                course1 = input("Please enter First course: ->")
                course2 = input("Please enter Second course: ->")
                course3 = input("Please enter Third course: ->")
                course4 = input("Please enter Fourth course: ->")
                
                studentObj = student_(student_id,student_name,course1,course2,course3,course4)
                Menu.StudentList.addStudent(studentObj)
                
                print("Student added: \n")
                print("Student ID: "+student_id)
                print("Student Name: "+student_name)
                print("Courses:")
                print("1: "+course1)
                print("2: "+course2)
                print("3: "+course3)
                print("4: "+course4)
                
                logmsg = f"Added student: StudentID: {student_id}, StudentName: {student_name}, Course1: {course1},Course2: {course2},Course3: {course3},Course4: {course4}"
                Menu.Applog.addLogEntry(LogEntry_(logmsg))
                
                Menu.StudentList.printStudentList_File()
                Menu.Applog.printLogEntries_File()
                
            else:
                Menu.Main()
    
    #option 2
    def SearchStudent():
        print(dblline)
        print("Search student")
        print(dblline)
        
        while True:
            inp = input("Would you like to search for another student y/n? ->   ")

            if inp == 'y':
                ID_inp = input("Please enter student ID to search: ->")
                Menu.StudentList.viewStudent_ByID(ID_inp)

            else:
                Menu.Main()
        
    #option 3
    def ListStudents():
        print(dblline)
        print("List students")
        print(dblline)
        print("\n")
        
        Menu.StudentList.viewStudentList()
    
        Menu.Main()
        
    #option 4
    def PrintAppLog():
        print(dblline)
        print("View App Log:")
        print(dblline)
        print("\n")
        
        Menu.Applog.viewLogEntries()

        Menu.Main()

#launches the application
menu = Menu()
Menu.Main()