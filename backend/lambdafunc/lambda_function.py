import boto3
import json

client = boto3.client('dynamodb')

def lambda_handler(event, context):
    operation = event.get('operation')
    if operation == 'add':
        return add_course(event, context)
    elif operation == 'query':
        return query_course(event, context)
    elif operation == 'delete':
        return delete_course(event, context)
    elif operation == 'update':
        return update_course(event, context)
    else:
        return {
            'statusCode': 400,
            'body': 'Invalid operation'
        }

def add_course(event, context):
    print(event)
    data = client.put_item(
        TableName='Courses',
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
        'body': 'successfully created item!',
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
    }
    return response

def query_course(event, context):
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

def delete_course(event, context):
    response = client.delete_item(
        TableName='Courses',
        Key={'name': {'S': event["name"]}}
    )
    return response

def update_course(event, context):
    response = client.update_item(
        TableName='Courses',
        Key={'name': {'S': event["name"]}},
        AttributeUpdates={
            'description': {'S': event["description"]},
            'secdatetime': {'SS': event["secdatetime"]},
            'students': {'NS': event["students"]},
            'teachers': {'NS': event["teachers"]},
        }
    )
    return response