#!/bin/bash

Local_File="$1"
Bucket_Name="$2"
Expiration="$3" 

s3_key=$(basename "$Local_File")

aws s3 cp "$Local_File" "s3://$Bucket_Name/$s3_key" 

aws s3 presign "s3://$Bucket_Name/$s3_key" --expires-in "$Expiration" 

 


