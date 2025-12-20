from bson import Timestamp
from datetime import datetime

def time_serializer(obj):
    if isinstance(obj, Timestamp):
        return {"time": obj.time, "inc": obj.inc}
    else:
        return str


def date_serializer(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    else:
        return str


"""
if __name__ == '__main__':
    str = {"_id": {"_data": "826944C4CC000000022B042C0100296E..."}, "operationType": "delete",
           "clusterTime": {"time": 1766114508, "inc": 2}, "wallTime": "2025-12-19T03:21:48.632000",
           "ns": {"db": "Park_collection", "coll": "Park_Master"}, "documentKey": {"_id": "6923ae31cdaac97078b0cb40"}}
    print(date_serializer(str))
"""
