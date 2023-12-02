import boto3
import json

client = boto3.client('dynamodb')

def lambda_handler(event, context):
    operation = event.get('operation')
    try:
        if operation == 'add_course':
            return add_course(event, context)
        elif operation == 'query_course':
            return query_course(event, context)
        elif operation == 'query_student':
            return query_student(event, context)
        elif operation == 'delete_course':
            return delete_course(event, context)
        elif operation == 'update_course':
            return update_course(event, context)
        elif operation == 'add_student_course':
            return add_student_course(event, context)
        elif operation == 'delete_student_course':
            return delete_student_course(event, context)
        elif operation == 'add_profile':
            return add_profile(event, context)
        elif operation == 'delete_profile':
            return delete_profile(event, context)
        else:
            return {
                'statusCode': 400,
                'body': 'Invalid operation'
            }
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }
#Checkmark

def add_course(event, context):
    try:
        print(event)
        data = client.put_item(
            TableName="Courses",
            Item={
                'name': {'S': event["name"]},
                'description': {'S': event["description"]},
                'secdatetime': {'SS': event["secdatetime"]},
                'students': {'NS': event["students"]},
                'teachers': {'NS': event["teachers"]},
            }
        )
        response = {
            'statusCode': 200,
            'body': 'Successfully created course!',
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
        }
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }
#Checkmark

def query_course(event, context):
    try:
        data = client.query(
            TableName='Courses',
            # IndexName='myindex',
            KeyConditionExpression='#name = :value',
            ExpressionAttributeValues={':value': {'S': event["name"]}},
            ExpressionAttributeNames={'#name': 'name'}
        )
        response = {
            'statusCode': 200,
            'body': json.dumps(data),
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
        }
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }
#Checkmark

def delete_course(event, context):
    try:
        response = client.delete_item(
            TableName='Courses',
            Key={'name': {'S': event["name"]}}
        )
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }
#Checkmark

def update_course(event, context):
    try:
        response = client.update_item(
            TableName='Courses',
            Key={'name': {'S': event["name"]}},
            AttributeUpdates={
                'description': {
                    'Action': 'PUT',
                    'Value': {'S': event["description"]}
                },
                'secdatetime': {
                    'Action': 'PUT',
                    'Value': {'SS': event["secdatetime"]}
                },
                'teachers': {
                    'Action': 'PUT',
                    'Value': {'SS': event["teachers"]}
                }
            }
        )
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }
#Checkmark


def add_student_course(event, context):
    try:
        response = client.update_item(
            TableName='Profiles',
            Key={'peoplesoftID': {'N': event["peoplesoftID"]}},
            AttributeUpdates={
                'courses': {
                    'Action': 'ADD',
                    'Value': {'SS': [event["name"]]}
                }
            }
        )
        courseName = (event["name"])[:event["name"].find(".")]
        response = client.update_item(
            TableName='Courses',
            Key={'name': {'S': courseName}},
            AttributeUpdates={
                'students': {
                    'Action': 'ADD',
                    'Value': {'NS': [event["peoplesoftID"]]}
                }
            }
        )
        
        response = {
            'statusCode': 200,
            'body': 'successfully added student to course!',
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
        }
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }


def delete_student_course(event, context):
    try:
        response = client.update_item(
            TableName='Profiles',
            Key={'peoplesoftID': {'N': event["peoplesoftID"]}},
            AttributeUpdates={
                'courses': {
                    'Action': 'DELETE',
                    'Value': {'SS': [event["name"]]}
                }
            }
        )
        courseName = (event["name"])[:event["name"].find(".")]
        response = client.update_item(
            TableName='Courses',
            Key={'name': {'S': courseName}},
            AttributeUpdates={
                'students': {
                    'Action': 'DELETE',
                    'Value': {'NS': [event["peoplesoftID"]]}
                }
            }
        )
        
        response = {
            'statusCode': 200,
            'body': 'successfully deleted student from course!',
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
        }
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }

def add_profile(event, context):
    try:
        print(event)
        data = client.put_item(
            TableName="Profiles",
            Item={
                'peoplesoftID': {'N': event["peoplesoftID"]},
                'username': {'S': event["username"]},
                'courses': {'SS': event["courses"]},
                'email': {'S': event["email"]},
                'NetID': {'S': event["NetID"]},
                'password': {'S': event["password"]},
                'permissions': {'N': event["permissions"]},

            }
        )
        response = {
            'statusCode': 200,
            'body': 'successfully created profile!',
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
        }
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }

def delete_profile(event, context):
    try:
        response = client.delete_item(
            TableName='Profiles',
            Key={'peoplesoftID': {'N': event["peoplesoftID"]}}
        )
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }

def query_student(event, context):
    try:
        data = client.query(
            TableName='Profiles',
            IndexName='peoplesoftID-index',
            KeyConditionExpression='#peoplesoftID = :value',
            ExpressionAttributeValues={':value': {'N': event["peoplesoftID"]}},
            ExpressionAttributeNames={'#peoplesoftID': 'peoplesoftID'}
        )
        response = {
            'statusCode': 200,
            'body': json.dumps(data),
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
        }
        return response
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status code': 500,
            'body': 'Internal Server Error'
        }