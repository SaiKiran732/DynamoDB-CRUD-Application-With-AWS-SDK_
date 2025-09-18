import boto3
from botocore.exceptions import ClientError

# Initialize a session using Amazon DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')  # Use the 'ap-south-1' region

# Connect to the 'users' table
table = dynamodb.Table('users')

# Function to delete all users from the table
def delete_all_users():
    try:
        # Scan the table to retrieve all user ids
        response = table.scan(ProjectionExpression='id')  # Only retrieve the 'id' field
        users = response.get('Items', [])

        if not users:
            print("No users found to delete.")
            return

        # Loop through the users and delete each one
        for user in users:
            user_id = user['id']
            delete_user(user_id)  # Delete each user by id
        print(f"All users have been deleted successfully.")
        
    except ClientError as e:
        print(f"Error occurred: {e.response['Error']['Message']}")

# Function to delete a user by id
def delete_user(user_id):
    try:
        # Perform the delete operation
        response = table.delete_item(
            Key={'id': user_id},
            ReturnValues='ALL_OLD'  # Returns the item that was deleted
        )

        # Check if the item was deleted
        if 'Attributes' in response:
            print(f"User with id {user_id} deleted successfully.")
            print(response['Attributes'])  # Print the deleted user's details
        else:
            print(f"User with id {user_id} not found.")
    except ClientError as e:
        print(f"Error occurred while deleting user {user_id}: {e.response['Error']['Message']}")

# Example usage: Delete all users
delete_all_users()
