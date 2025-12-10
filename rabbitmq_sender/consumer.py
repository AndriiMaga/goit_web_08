import pika
from models import Contact

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', port=5672))
channel = connection.channel()

channel.queue_declare(queue='queue', durable=True)


def callback(ch, method, properties, body):
    print("Got message:", body)
    contact_id = body.decode()
    contact = Contact.objects(id=contact_id).first()
    contact.email_sent = True
    contact.save()

channel.basic_consume(queue='queue', on_message_callback=callback)
channel.start_consuming()