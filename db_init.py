from pymongo import MongoClient
from models import heros
from models import monstres

# Connexion locale (MongoDB doit être lancé)
client = MongoClient("mongodb://localhost:27017/")
db = client["db_game"]           

collection = db["heros"] 
personnages = list(collection.find())

col_heros = db["heros"]
col_monstres = db["monstres"]

col_heros = col_heros.insert_many(heros)  
col_monstres = col_monstres.insert_many(monstres)