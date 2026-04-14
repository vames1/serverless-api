import json
import boto3
import uuid
import logging
from datetime import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('todos')

def handler(event, context):
    logger.info(f"Event: {json.dumps(event)}")
    
    http_method = event.get('httpMethod', '')
    path = event.get('path', '')
    
    logger.info(f"Method: {http_method}, Path: {path}")
    
    try:
        if http_method == 'POST' and path == '/todos':
            return create_todo(event)
        elif http_method == 'GET' and path == '/todos':
            return list_todos()
        elif http_method == 'GET' and path.startswith('/todos/'):
            todo_id = path.split('/')[-1]
            return get_todo(todo_id)
        elif http_method == 'PUT' and path.startswith('/todos/'):
            todo_id = path.split('/')[-1]
            return update_todo(todo_id, event)
        elif http_method == 'DELETE' and path.startswith('/todos/'):
            todo_id = path.split('/')[-1]
            return delete_todo(todo_id)
        else:
            return response(404, {'message': 'Route not found', 'method': http_method, 'path': path})
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return response(500, {'message': str(e)})

def create_todo(event):
    body = json.loads(event.get('body', '{}'))
    todo = {
        'id': str(uuid.uuid4()),
        'title': body.get('title', 'Untitled'),
        'completed': False,
        'created_at': datetime.utcnow().isoformat()
    }
    table.put_item(Item=todo)
    return response(201, todo)

def list_todos():
    result = table.scan()
    return response(200, result.get('Items', []))

def get_todo(todo_id):
    result = table.get_item(Key={'id': todo_id})
    item = result.get('Item')
    if not item:
        return response(404, {'message': 'Todo not found'})
    return response(200, item)

def update_todo(todo_id, event):
    body = json.loads(event.get('body', '{}'))
    result = table.get_item(Key={'id': todo_id})
    if not result.get('Item'):
        return response(404, {'message': 'Todo not found'})
    table.update_item(
        Key={'id': todo_id},
        UpdateExpression='SET title = :title, completed = :completed',
        ExpressionAttributeValues={
            ':title': body.get('title', result['Item']['title']),
            ':completed': body.get('completed', result['Item']['completed'])
        }
    )
    return response(200, {'message': 'Todo updated successfully'})

def delete_todo(todo_id):
    result = table.get_item(Key={'id': todo_id})
    if not result.get('Item'):
        return response(404, {'message': 'Todo not found'})
    table.delete_item(Key={'id': todo_id})
    return response(200, {'message': 'Todo deleted successfully'})

def response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(body)
    }
