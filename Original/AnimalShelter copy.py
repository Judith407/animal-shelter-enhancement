from pymongo import MongoClient
import os

class AnimalShelter:

    def __init__(self):

        # environment variables for security
        USER = os.getenv("MONGO_USER", "aacuser")
        PASS = os.getenv("MONGO_PASS", "PasswordforClass2025")
        HOST = os.getenv("MONGO_HOST", "nv-desktop-services.apporto.com")
        PORT = int(os.getenv("MONGO_PORT", 30855))
        DB = os.getenv("MONGO_DB", "AAC")
        COL = os.getenv("MONGO_COL", "animals")

        try:
            self.client = MongoClient(
                f'mongodb://{USER}:{PASS}@{HOST}:{PORT}'
            )
            self.database = self.client[DB]
            self.collection = self.database[COL]

        except Exception as e:
            print("Database connection error:", e)


    def create(self, data):

        # Added validation and exception handling for reliability
        try:
            if data:
                result = self.collection.insert_one(data)
                return True if result.inserted_id else False
            else:
                return False

        except Exception as e:
            print("Create operation error:", e)
            return False


    def read(self, query):

        # Added exception handling for better search functionality for the database

        try:
            if query:
                return list(self.collection.find(query))
            else:
                return list(self.collection.find({}))

        except Exception as e:
            print("Read operation error:", e)
            return []


    def update(self, search_query, update_values):

        #Added validation and exception handling

        try:
            if search_query and update_values:
                result = self.collection.update_one(
                    search_query,
                    {"$set": update_values}
                )
                return result.modified_count
            else:
                return 0

        except Exception as e:
            print("Update operation error:", e)
            return 0


    def delete(self, delete_query):

        #Added exception handling for safer operations
        try:
            if delete_query:
                result = self.collection.delete_one(delete_query)
                return result.deleted_count
            else:
                return 0

        except Exception as e:
            print("Delete operation error:", e)
            return 0