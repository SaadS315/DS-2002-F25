import requests
import os
import boto3 
import logging
from botocore.exceptions import ClientError 

def download_file(url, file_path):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()

        with open(file_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        print(f"File downloaded to {file_path}")
    
    except requests.exceptions.RequestException as e:
        print(f"Error downloading: {e}")


image_url = "https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExdWFrb3Q2cW5nbTlmZ2xsdHFtaWZsM3VkN2djM3FiNm4xbnY3b3lwYSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ddZ2mYhxhh69wEpSVz/giphy.gif"
file = "downloaded_image.gif"
path = os.path.join(os.getcwd(), file) # Saves to current directory

download_file(image_url, path) 

def upload_to_s3(local_path, bucket_name, object_name):
    s3 = boto3.client("s3")
    s3.upload_file(local_path, bucket_name, object_name) 


bucket_name = "ds2002-f25-xpc9wd"
object_name = "downloaded_image.gif"
expires_in = 3600 

upload_to_s3(path, bucket_name, object_name)

def generate_presigned_url(bucket_name, object_name, expiration=3600):
    """Generate a presigned URL to share an S3 object

    :param bucket_name: string
    :param object_name: string
    :param expiration: Time in seconds for the presigned URL to remain valid
    :return: Presigned URL as string. If error, returns None.
    """

    # Generate a presigned URL for the S3 object
    s3_client = boto3.client('s3')
    


    try: 
        response = s3_client.generate_presigned_url(
            'get_object',
            Params={'Bucket': bucket_name, 'Key': object_name},
            ExpiresIn=expiration
        ) 
        return response
    except ClientError as e: 
        logging.error(e)
        return None

url = generate_presigned_url(bucket_name, object_name, expires_in)
print(url)
