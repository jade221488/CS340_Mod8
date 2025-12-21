# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient(f'mongodb://{USER}:{PASS}@{HOST}:{PORT}')
        self.database = self.client[DB]
        self.collection = self.database[COL] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        
        if data is not None and isinstance(data, dict): 
            
            try:
                
               result = self.collection.insert_one(data)
               return True if result.inserted_id else False
            
            except Exception as e:
                
                print("Failed to insert record:", e)
                return False
            
            #self.database.animals.insert_one(data)  # data should be dictionary             
        else: 
            
            raise Exception("Nothing to save, because data parameter is empty") 

    # Create method to implement the R in CRUD.
    def read(self, query):
        
        try:
            
            cursor = self.collection.find(query)
            results = list(cursor)
            return results
        
        except Exception as e: 
            
            print("Failed to read document:", e)
            return[]
        
    #Create method to implement the U in CRUD
    def update(self, query, newQuery):
       
        if not isinstance(query, dict) or not isinstance(newQuery, dict):
            
            raise Exception("Both query and new query must be dictionaries.")

        try:
            result = self.collection.update_many(query, newQuery)
            return result.modified_count
        
        except Exception as e:
            
            print("Failed to update record:", e)
            return 0
        
    #Create method to implement the D in CRUD\
    def delete(self, query):
       
        if not isinstance(query, dict):
            
            raise Exception("Query must be a dictionary.")

        try:
            
            result = self.collection.delete_many(query)
            return result.deleted_count
        
        except Exception as e:
            
            print("Failed to delete record:", e)
            return 0