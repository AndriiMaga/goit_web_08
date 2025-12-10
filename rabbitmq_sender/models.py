import mongoengine
from mongoengine import StringField, EmailField, BooleanField, connect

connect(db='contacts_db')

class Contact(mongoengine.Document):
    fullname = mongoengine.StringField()
    email = mongoengine.EmailField()
    email_sent = mongoengine.BooleanField(default=False)