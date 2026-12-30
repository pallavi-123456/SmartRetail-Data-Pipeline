
import os
import boto3
from dotenv import load_dotenv

load_dotenv()

bucket_name = os.getenv("S3_BUCKET_NAME")

s3 = boto3.client("s3")

files = ["customers.csv", "products.csv", "orders.csv"]

for file in files:
    file_path = os.path.join("data", "raw", file)

    s3.upload_file(
        file_path,
        bucket_name,
        f"raw/{file}"
    )

    print(f"{file} uploaded successfully!")
