import pymongo
import configparser
from datetime import datetime
from kafka import KafkaProducer
from bson import ObjectId, Timestamp
import json
from config import config_decr as cd

class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, ObjectId):
            return str(obj)
        if isinstance(obj, Timestamp):
            return {"time": obj.time, "inc": obj.inc}
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

def cdc_kafka():

    config = configparser.ConfigParser()
    config.read('config/config.ini')

    __client = cd.decrypt_message(config.get('Mongo', 'connection'))
    __database = config.get('Mongo', 'db_name')
    __collection = config.get('Mongo', 'collection')

    db_client = pymongo.MongoClient(__client)
    db_name = db_client[__database]
    coll_name = db_name[__collection]

    try:
        ###Connect to Kafka producer
        producer = KafkaProducer(
            bootstrap_servers=['localhost:9092'],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )

        ###Pass the topic
        topic_name = 'mongo-cdc'
        output={}
        change_stream = coll_name.watch(full_document="updateLookup")

        print(f"Listening for messages on topic: {topic_name}...")
        for change in change_stream:
            event_type = change["operationType"]

            if event_type == "insert":
                output = {
                    "event": "insert",
                    "document": change["fullDocument"]
                }
                print("inserted : ", output)

            elif event_type == "update":
                output = {
                    "event": "update",
                    "document": change.get("fullDocument"),
                    "updateDescription": change.get("updateDescription")
                }
                print("updated : ", output)

            elif event_type == "delete":
                output = {
                    "event": "delete",
                    "documentKey": change["documentKey"]
                }
                print("deleted : ", output)

            doc=json.dumps(output, cls=CustomEncoder)
            producer.send(topic_name, doc)
            producer.flush()

    except Exception as e:
        print(f"An error occurred: {e}")
