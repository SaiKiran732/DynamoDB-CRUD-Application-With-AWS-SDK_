import boto3
from botocore.exceptions import ClientError

# Initialize a session using Amazon DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')  # Use the 'ap-south-1' region

# Connect to the 'users' table
table = dynamodb.Table('users')

# Function to update a user
def update_user(user_id, name=None, email=None):
    try:
        # Dynamically build the update expression
        update_expression = "SET"
        expression_values = {}
        
        if name:
            update_expression += " #name = :name,"
            expression_values[":name"] = name
        if email:
            update_expression += " #email = :email,"
            expression_values[":email"] = email

        # Remove trailing comma
        update_expression = update_expression.rstrip(',')

        # Perform the update
        response = table.update_item(
            Key={'id': user_id},
            UpdateExpression=update_expression,
            ExpressionAttributeNames={
                '#name': 'name',
                '#email': 'email'
            },
            ExpressionAttributeValues=expression_values,
            ReturnValues='ALL_NEW'
        )
        print(f"User {user_id} updated successfully.")
        print(response['Attributes'])
    except ClientError as e:
        print(f"Error occurred: {e.response['Error']['Message']}")

# Example usage: Update user with id 'U123'
update_user('U123', name='Alice Cooper', email='alice_new@example.com')  # Update Alice
