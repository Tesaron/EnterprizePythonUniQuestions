#ITEPA3-11 Assignment Question 1

'''
Author : Marcelle Prinsloo 9412295097081

Scenario: Multi-threaded Task Processing System for a Distributed Data Processing
Platform
Scenario:
You are tasked with developing a Python application for a distributed data processing
platform. The platform processes large datasets across dierent nodes in a network. Each
node can handle multiple tasks simultaneously, but task execution must be managed
eciently to ensure optimal resource usage and prevent data inconsistencies.
Your task is to implement a multi-threaded task assignment system where tasks are
distributed to a limited number of workers. Each worker can process multiple tasks, but
their capacity is limited. The platform should also track task progress and handle
concurrent operations safely.

Question 1: Multi-threaded Task Processing System

Task 1.1: Write a Python program to simulate a task processing system. The system should have the following functionality:
A list of tasks to process.
Each task should have a unique ID and an associated processing time (randomized).
The system should be able to distribute tasks to workers for concurrent execution.
Use the threading module to simulate the task processing by workers.


'''

import threading
import time
import logging
import random
import os
import sys

#Worker Object
class Workers_:
    def __init__(self,WorkerLst=None):
        if WorkerLst is None:
            self.WorkerLst = []
        else:
            self.WorkerLst = WorkerLst
            
    def gen_WorkerList(self,WorkerCount):
        Count = int(WorkerCount)
        for i in range (Count):
            currWorker = ("Worker "+ str(i+1))
            #used for loop test
            #print(currWorker)
            self.WorkerLst.append(currWorker)       
        return self.WorkerLst

#Task Object
class Tasks_:
    def __init__(self,TaskLst=None):
        if TaskLst is None:
            self.TaskLst = []
        else:
            self.TaskLst = TaskLst
    
    def gen_TaskList(self,TaskCount):
        Count = int(TaskCount)
        for i in range (Count):
            currTask = ("Task "+ str(i+1))
            self.TaskLst.append(currTask)    
        return self.TaskLst

#threading module - since Q1.2 specifies using threading, the assumption is this part needs to be done simulated. Threading/Thread safe version to be done in question 1.2
class AssignWork_:

    def __init__(self,tasks=None,workers=None):      
        
        if tasks is None:
            self.TasksArr = []
        else:
            self.TasksArr = tasks
        
        if workers is None:
            self.WorkersArr=[]
        else:
            self.WorkersArr=workers
    
    def randWorkAssign(self):
        
        WorkArr =[]
        workersCount= len(self.WorkersArr)-1
        
        for i in self.TasksArr:
            workerInd= random.randint(0,workersCount)
            t = str(i)
            w = str(self.WorkersArr[workerInd])
            print(t+" assigned to "+w)
            #WorkArr.append(work)         
            r = random.random()
            time.sleep(r)
            print (t+" completed by "+w)


#menu class
sngline = "-----------------------------------------------------------------\n"
dblline = "\n=================================================================\n"    
class Menu():
    
    Workers=""
    Tasks=""    
    
    def Main():     
 
        print(dblline)
        print("Welcome to the Task Processing system")
        print(dblline)
        Menu.workersInp()
        print(f"Workers: ",Menu.Workers," Tasks: ",Menu.Tasks)
        Menu.Run()

    def workersInp():
        Workers = input("Please Enter number of Workers: ")
        if (Workers.isnumeric() == True):
            Menu.Workers = Workers
            Menu.tasksInp()

        else:
            print("Please choose a valid option\n")
            Menu.workersInp()
        print(sngline)
    
    def tasksInp():
        Tasks = input("Please Enter number of Tasks: ")
        if (Tasks.isnumeric() != True):
            print("Please choose a valid option\n")
            Menu.tasksInp()
        else:
            Menu.Tasks = Tasks
        print(sngline)
        
    def Run():
           
        WorkersObj = Workers_()
        WorkersList = [] 
        WorkersList = WorkersObj.gen_WorkerList(Menu.Workers)
        
        TaskObj = Tasks_()
        TaskList = []
        TaskList = TaskObj.gen_TaskList(Menu.Tasks)
        
        WorkObj = AssignWork_(TaskList,WorkersList)
        WorkList = []
        WorkList = WorkObj.randWorkAssign()
        
        
#launches the application
menu = Menu()
Menu.Main()
