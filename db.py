import pymongo
from task_collection import Task
def connect():
    
    try:
        client=pymongo.MongoClient("mongodb://localhost:27017")

        return client
    except:
        print("Error occured in connecting the db")

