from pymongo import MongoClient

MONGO_URI = "mongodb+srv://romeronicolas340_db_user:OvZXlsX1VNTjiX82@mongodb.wqtueuq.mongodb.net/?appName=Mongodb"

client = MongoClient(MONGO_URI)
db = client["gestor_tareas"]      
tareas_collection = db["tareas"]  
