from app.core.config import settings
import boto3
from botocore.config import Config

my_config = Config(
  region_name=settings.aws_region,
  signature_version='v4',
  retries = {
    'max_attempts': 3,
    'mode': 'standard'
  }
)

s3_client = boto3.client('s3', 
aws_access_key_id=settings.aws_access_key,
aws_secret_access_key=settings.aws_secret_key,
config=my_config)
