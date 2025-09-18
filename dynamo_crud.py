import boto3
from botocore.exceptions import ClientError

# Initialize a session using Amazon DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')  # Use the 'ap-south-1' region

# Connect to the 'users' table
table = dynamodb.Table('users')

# Function to create a user
def create_user(user_id, name, email):
    try:
        # Ensure 'id' is the partition key in the table
        response = table.put_item(
            Item={
                'id': user_id,  # The partition key 'id' as per your table schema
                'name': name,
                'email': email
            }
        )
        print(f"User {name} created successfully.")
        print(response)
    except ClientError as e:
        print(f"Error occurred: {e.response['Error']['Message']}")

# Call the function with example data for 4 users
create_user('U123', 'Alice', 'alice@example.com')
create_user('U124', 'Bob', 'bob@example.com')
create_user('U125', 'Charlie', 'charlie@example.com')
create_user('U126', 'David', 'david@example.com')
