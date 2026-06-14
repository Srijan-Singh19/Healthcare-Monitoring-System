# import json
# import random
# import boto3
# from datetime import datetime

# kinesis = boto3.client(
#     "kinesis",
#     region_name="ap-south-1"
# )

# STREAM_NAME = "healthcare-stream"

# for i in range(30):

#     patient = {
#         "patient_id": f"P{100+i}",

#         "heart_rate": random.randint(60, 150),

#         "oxygen_level": random.randint(80, 100),

#         "blood_pressure": random.randint(100, 170),

#         "timestamp": str(datetime.now())
#     }

#     kinesis.put_record(
#         StreamName=STREAM_NAME,
#         Data=json.dumps(patient),
#         PartitionKey=patient["patient_id"]
#     )

#     print("Sent:", patient)

# print("30 records sent successfully!")

import json
import random
import boto3
import os
from datetime import datetime

kinesis = boto3.client(
    "kinesis",
    region_name="ap-south-1"
)

STREAM_NAME = "healthcare-stream"

os.makedirs("generated_data", exist_ok=True)

for i in range(30):

    patient = {
        "patient_id": f"P{100+i}",
        "heart_rate": random.randint(60,150),
        "oxygen_level": random.randint(80,100),
        "blood_pressure": random.randint(100,170),
        "timestamp": str(datetime.now())
    }

    # send to kinesis
    kinesis.put_record(
        StreamName=STREAM_NAME,
        Data=json.dumps(patient),
        PartitionKey=patient["patient_id"]
    )

    # save local copy
    filename = f"generated_data/{patient['patient_id']}.json"

    with open(filename,"w") as f:
        json.dump(patient,f)

    print("Sent:", patient)

print("30 records sent!")