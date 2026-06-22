from pymongo import MongoClient

class AnimalShelter:

   def __init__(self):
       USER = 'aacuser'
       PASS = 'PasswordforClass2025'
       HOST = 'nv-desktop-services.apporto.com'
       PORT = 30855
       DB = 'AAC'
       COL = 'animals'

       self.client = MongoClient(f'mongodb://{USER}:{PASS}@{HOST}:{PORT}')
       self.database = self.client[DB]
       self.collection = self.database[COL]

   def create(self, data):
       if data:
           result = self.collection.insert_one(data)
           return True if result.inserted_id else False
       else:
           return False

   def read(self, query):
       if query:
           return list(self.collection.find(query))
       else:
           return list(self.collection.find({}))
   def update(self, search_query, update_values):
       if search_query and update_values:
           result = self.collection.update_one(search_query, {"$set": update_values})
           return result.modified_count
       else: 
           return 0
          
   def delete(self, delete_query):
       if delete_query:
           result = self.collection.delete_one(delete_query)
           return result.deleted_count
       else:
           return 0
