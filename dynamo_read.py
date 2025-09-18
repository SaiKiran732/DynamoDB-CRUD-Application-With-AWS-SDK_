import boto3
from botocore.exceptions import ClientError

# Initialize a session using Amazon DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')  # Use the 'ap-south-1' region

# Connect to the 'users' table
table = dynamodb.Table('users')

# Function to read a user
def read_user(user_id):
    try:
        # Get the item from DynamoDB using the partition key
        response = table.get_item(
            Key={
                'id': user_id
            }
        )
        if 'Item' in response:
            print(f"User found: {response['Item']}")
        else:
            print(f"User with id {user_id} not found.")
    except ClientError as e:
        print(f"Error occurred: {e.response['Error']['Message']}")

# Example usage: Read user with id 'U123'
read_user('U123')  # Read Alice
