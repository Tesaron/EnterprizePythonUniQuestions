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

Task 1.2: Modify your program to ensure thread safety when accessing and updating the task list. Use threading.Lock to
prevent race conditions that could occur if multiple workers are attempting to access the task list simultaneously


'''

import threading
import time
import logging
import random
import os
import sys
from threading import Lock, Thread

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

#threading module - since Q1.2 specifies using threading, Random users are given random tasks and thread safely done
balance_lock = Lock()

# Function to simulate assigning Tasks to workers
def taskAssignment(task,worker):
    with balance_lock:
        print(f"{worker} assigned {task}")

#Threading each task to random worker then adding the total time it took for all executions
def threading(workers,tasks):
    total_time=0
    threads = []
    for t in tasks:
        r =random.randrange(0,len(workers))
        w = workers[r]
        thread = Thread(target=taskAssignment, args=(t,w,))
        threads.append(thread)
        thread.start()
        r = random.random()
        time.sleep(r)
        total_time += r
        tm = "%0.2f"% r
        print(f"{w} completed {t} Time: {tm}s")
        
    for thread in threads:
        thread.join()
    return total_time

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
        
        print("Starting task assignment simulation...") 
           
        WorkersObj = Workers_()
        WorkersList = [] 
        WorkersList = WorkersObj.gen_WorkerList(Menu.Workers)
        
        TaskObj = Tasks_()
        TaskList = []
        TaskList = TaskObj.gen_TaskList(Menu.Tasks)
        
        totaltime = threading(WorkersList,TaskList)
        tm = "%0.2f"% totaltime
        print("All Tasks have been completed, Total Time: "+tm)
        
        
#launches the application
menu = Menu()
Menu.Main()
