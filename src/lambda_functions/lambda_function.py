from src.connectors.s3_connector import s3Connector
from src.services.metadata_extract import MetadataExtractor
from src.config.settings import ARCHIVE_FOLDER

def lambda_handler(event, context):
    print("==============Metadata agent started===============")
    
    

    # Get s3 event info
    record = event['Records'][0]

    bucket_name = record['s3']['bucket']['name']
    file_name = record['s3']['object']['key']
    
    print(f"Bucket: {bucket_name}")
    print(f"File_Name: {file_name}")
    
    
    # Read file from s3
    connector = s3Connector()
    
    print("S3 connector created")
    file_content = connector.read_file(
        bucket = bucket_name,
        Key=file_name
    )
    print(file_content)
    
    # Extract Metadata 
    metadata_extractor = MetadataExtractor()
    
    metadata = metadata_extractor.extract_csv_metadat(file_content)
    
    print(metadata)
    
    archival_location = s3Connector.file_archival(
        bucket_name=bucket_name,
        file_key= file_name,
        archive_folder= ARCHIVE_FOLDER
    )
    print (f"Archived to {archival_location}")
    
    return{
        "StatusCode" : 200,
        "body":metadata
    }
    