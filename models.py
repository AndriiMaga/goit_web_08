import mongoengine
from mongoengine import connect
from config import MONGO_URI, DB_NAME

connect(db = DB_NAME, host = MONGO_URI)

class Author(mongoengine.Document):
    fullname = mongoengine.StringField()
    born_date = mongoengine.StringField()
    born_location = mongoengine.StringField()
    description = mongoengine.StringField()

class Quote(mongoengine.Document):
    author = mongoengine.ReferenceField(Author)
    quote = mongoengine.StringField()
    tags = mongoengine.ListField(mongoengine.StringField())

