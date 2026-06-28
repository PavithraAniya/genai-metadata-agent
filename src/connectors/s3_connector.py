import boto3
from datetime import datetime
import os



class s3Connector:
    def __init__(self):
        self.s3 = boto3.client("s3")
    
    def read_file(self, bucket, key):
        response = self.s3.get_object(
            Bucket= bucket,
            Key= key
        )
        
        file_content= response["Body"].read().decode("utf-8")
        return file_content
    def file_archival(self,bucket_name, file_key, archive_folder):
        
        today= datetime.now()
        
        # Get file name
        file_name =os.path.basename(file_key)
        # Create archive path
        archive_key = (f"archive_folder/{today.year}/"
               f"{today.month}/"
               f"{today.day}/"
               f"{today.hour}/"
               f"{today.minute}/"
               f"{today.second}/"
               f"{file_name}") 
        
        self.s3.copy_object(
            Bucket= bucket_name,
            CopySource={
                'Bucket':bucket_name,
                'Key': file_key
            },
            Key= archive_key
        )
        print("File copied successfully")

        self.s3.delete_object(
            Bucket = bucket_name,
            Key = file_key
        )

        print("Original file deleted successfully")
        return archive_key
        print (f"Archived to {archive_key}")
    