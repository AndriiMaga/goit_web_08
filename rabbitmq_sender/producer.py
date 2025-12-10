from faker import Faker
from rabbitmq_sender.models import Contact
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', port=5672))
channel = connection.channel()

channel.queue_declare(queue='queue', durable=True)

fake = Faker()

count = 10

for i in range(count):
    contact = Contact(fullname=fake.name(), email=fake.email())
    contact.save()
    contact_id = str(contact.id)
    channel.basic_publish(exchange='', routing_key='queue', body=str(contact_id))