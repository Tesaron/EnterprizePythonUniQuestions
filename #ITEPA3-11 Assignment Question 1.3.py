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

Task 1.3: Extend your system to manage task execution limits for workers. Each worker has a maximum number of tasks
they can handle concurrently. If a worker reaches their capacity, tasks should be assigned to another worker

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

#threading module
balance_lock = Lock()

# Function to simulate assigning Tasks to workers
def taskAssignment(task,worker):
    with balance_lock:
        print(f"{worker} assigned {task}")


#Threading each task to random worker then adding the total time it took for all executions.
def threading(workers,tasks):
    total_time=0
    w_cn = len(workers)
    t_cn = len(tasks)-1
    w_mx = w_cn-1
    maxTasks,remainder = divmod(t_cn,w_cn)    
    Wcounter = 0
    Tcounter = 0
    
    threads = []
    for t in tasks:
        w = workers[Wcounter]
        thread = Thread(target=taskAssignment, args=(t,w,))
        threads.append(thread)
        thread.start()
        r = random.random()
        time.sleep(r)
        tm = "%0.2f"% r
        print(f"{w} completed {t} Time: {tm}s")
        Tcounter +=1
        total_time += r
        
        if Wcounter!= w_mx and Tcounter == maxTasks:
            Wcounter+=1
            Tcounter=0
        
        
    for thread in threads:
        thread.join()
    
    ttm = "%0.2f"% total_time
    print("Total Time: "+ttm+"s")
 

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
        
        #print(WorkersList)
        #print(TaskList)
        threading(WorkersList,TaskList)
        print("All Tasks have been completed")
        
        
#launches the application
menu = Menu()
Menu.Main()
