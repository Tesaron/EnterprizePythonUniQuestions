#ITEPA3-11 Assignment Question 2.1
'''
Author : Marcelle Prinsloo 9412295097081

You are tasked with creating a Task Management System for a small team in a company. In particular, the system should be
able to create dierent types of tasks (e.g., Development, Testing, Documentation) and assign them to employees,
particularly Alice. The system will need to notify Alice when her tasks' statuses change, ensuring that she is always up to
date with her work. This system must incorporate Design Patterns such as:
Factory Method Pattern: For dynamically creating dierent types of tasks.
Observer Pattern: To notify Alice when her task status changes.
Singleton Pattern: To ensure that there is only one instance of the TaskManager throughout the system.
You are required to implement a Python program that allows tasks to be created, assigned, and updated, with proper
notications to the users whenever there is a change in their assigned tasks' status. The system should support dynamic
user implementation for better practice (i.e., allowing multiple users to be implemented.).

Task 2.1:
Create tasks dynamically using the Factory Method Pattern.
*Assign the created tasks to users dynamically (not limited to just Alice).
*Change the status of the tasks (e.g., from "In Progress" to "Completed").
*Notify users when their task statuses change using the Observer Pattern.

Steps to Demonstrate Functionality:
*Create at least three tasks (e.g., Development, Testing, Documentation).
*Assign these tasks to dynamically implemented users, starting with Alice.
*Change the status of each task (e.g., from "In Progress" to "Completed").
*Ensure users are notied when their task statuses change.


'''

import os
import sys
import random

#Task Object
class Task_():
    Tasklist =[]
    def __init__(self,user,tasktype,taskdesc,progress):
        self.User = user
        self.TaskType = tasktype
        self.TaskDesc = taskdesc
        self.Progress = progress


class TaskList_(Task_):

    def __init__(self,TaskList=None):
        if TaskList is None:
            self.TaskList = []
        else:
            self.TaskList = TaskList
    
    def addTask(self,Task):
        self.TaskList.append(Task)
        message = ("{}: {}, Assigned to {}, Status: {}".format(Task.TaskType,Task.TaskDesc,Task.User,Task.Progress))
        Notifier_(message)
    
    def changeProgress(self):
        message=""
        for Task in self.TaskList:
            Notifier_("Task Status updated to In Progress.")
            Task.Progress = "In Progress"
            message = ("{} notified: {}: {}, Status: {} \n".format(Task.User,Task.TaskType,Task.TaskDesc,Task.Progress))
            Notifier_(message)
            
            Notifier_("Task Status updated to Completed.")
            Task.Progress = "Completed"
            message = ("{} notified: {}: {}, Status: {} \n".format(Task.User,Task.TaskType,Task.TaskDesc,Task.Progress))
            Notifier_(message)
            

#observer class
class Notifier_():

    def __init__(self,message):
        print(message)
        AppLog.append(message)

#Global Variable
AppLog = []   
#menu class
sngline = "-----------------------------------------------------------------\n"
dblline = "\n=================================================================\n"  

class Menu():
    UserList=["User1","User2","User3"]
    TaskList = TaskList_()
    
    def Main():     
        
        print(dblline)
        print("Welcome to the Task Management System")
        print(dblline)
        print("Please select one of the following options: ")
        print(sngline)

        print("1.   Create new User")
        print("2.   Create new Task")
        print("3.   Change Task Progress")
        print("4.   Print Log")
        print("q.   Quit")
        print(sngline)
        
        

        inp = input("Please select your option ->   ")
        
        if(inp == '1'):
            Menu.CreateUser()
            
        
        elif(inp == '2'):
            Menu.CreateTask()
        
        elif(inp == '3'):
            Menu.ChangeProgress()
        
        elif(inp == '4'):
            Menu.PrintLog()
        
        elif (inp == 'q'):
            conf = input ("Are you sure you wish to exit? y/n ->  ")
            if (conf == 'y'):
                sys.exit()
                
            elif (conf =='n'):
                Menu.Main()
            else:
                print("Please choose a valid option\n")
        
        else:
            print("Please choose a valid option\n")
            
    def CreateUser():
        
        while True:
            inp = input ("Do you want to add another Patient? y/n: -> ")
            
            if(inp =='n'):
                #test if userslist appends correctly
                #for i in Menu.UserList:
                    #print(i)
                Menu.Main()
                
            elif(inp=='y'):
                print(dblline)
                user = input("Please enter a user name: ")
                print(dblline)
                Menu.UserList.append(user)
                print('\n')
                print("User added: {}".format(user))
                print('\n')
            
            else:print("Please choose a valid option\n")
    
    
    def CreateTask():
        User=None
        tasktype=None
        taskdesc=None
        progress="To Do"
        
        #Tasktypes: Planning, Developing, Testing
        print(dblline)
        print("Current Task Options")
        print(dblline)
        print("1.   Add new Task")
        print("b.   Back\n")
       
        while True: 
            inp = input("Please select your option ->   ") 
            
            #Add new Task : user,tasktype,taskdesc,progress
            if (inp == '1'):
                print(sngline)
                print('\n')
                                                    
                #Tasktypes: Planning, Developing, Testing
                print(sngline)
                print('\n')
                
                while True:
                    print("Tasktypes: \n1.Planning \n2.Developing \n3.Testing")
                    Tasktype_inp = int(input("Please select a task type:"))
                    
                    if Tasktype_inp==1: 
                        tasktype = "Planning Task" 
                        break
                    
                    elif Tasktype_inp==2: 
                        tasktype = "Development Task"
                        break
                    
                    elif Tasktype_inp==3: 
                        tasktype = "Testing Task"
                        break
                    
                    else: print("Please choose a valid option\n")
                
                
                #taskdesc
                print(sngline)
                print('\n')
                taskdesc = input("Please enter a Task Description: ")
                
                
                #progress : To do, In Progress, Completed
                print(sngline)
                print('\n')
                msg = "Task Created: {}, Progress set to: {}".format(taskdesc,tasktype)
                Notifier_(msg)
                '''
                TODO
                
                add task to task list using task object
                
                '''
                #user
                User_input = input("Would you like to select a user(y) or assign at random(n): y/n")
                max_indx = len(Menu.UserList)
                
                if(User_input=='y'):
                    
                    
                    for i in range (max_indx):
                        print("{}.{}".format(i,Menu.UserList[i]))
                    
                    while True:
                        User_sel = int(input("Please select user ->   "))
                        
                        if User_sel > (max_indx):
                            print("Incorrect selection, please select valid option \n")
                            User_sel = int(input("Please select user ->   "))
                        else:
                            User = Menu.UserList[User_sel]
                            break
                
                elif(User_input=='n'):
                    rand_indx = random.randrange(0,max_indx)
                    User = Menu.UserList[rand_indx]
                
                else:print("Please choose a valid option\n")
                
                newTask = Task_(User,tasktype,taskdesc,progress)
                Menu.TaskList.addTask(newTask)
                Menu.CreateTask()
            
            #back to prev menu
            elif(inp=='b'):
                Menu.Main()
            
            else:print("Please choose a valid option\n")
                
                                
    def ChangeProgress():
        print(dblline)
        print("Current Task Options")
        print(dblline)
        print("1.   Change Task Progress manually")
        print("2.   Change Task Progress Automated (simulation)")
        print("b.   Back\n")

        while True: 
            inp = input("Please select your option ->   ") 
            
            #Add new Task : user,tasktype,taskdesc,progress
            if (inp == '1'):
                print(sngline)
                print('\n')
                print("Out of scope for project - Not neccesary, automating the changes")
                    
            
            #back to prev menu
            elif(inp=='2'):
                print(sngline)
                print('\n')
                Menu.TaskList.changeProgress()
                Menu.Main()
            
            #back to prev menu
            elif(inp=='b'):
                Menu.Main()
                
            else:print("Please choose a valid option\n")
    
    def PrintLog():
        for i in AppLog:
            print(i)
        Menu.Main()

#launches the application
menu = Menu()
Menu.Main()
