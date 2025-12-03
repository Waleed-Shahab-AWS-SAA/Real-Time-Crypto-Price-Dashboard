import os
import json
import boto3
from boto3.dynamodb.conditions import Key
from decimal import Decimal

# Initialize DynamoDB resource
dynamodb = boto3.resource('dynamodb')
TABLE = os.environ.get('TABLE_NAME', 'crypto_prices')
table = dynamodb.Table(TABLE)

# Helper to convert Decimal to float for JSON
def decimal_default(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError

# Get latest price for a symbol
def get_latest(symbol):
    resp = table.query(
        KeyConditionExpression=Key('symbol').eq(symbol),
        ScanIndexForward=False,  # descending order
        Limit=1
    )
    items = resp.get('Items', [])
    return items[0] if items else {}

# Get price history between timestamps
def get_range(symbol, frm, to):
    resp = table.query(
        KeyConditionExpression=Key('symbol').eq(symbol) & Key('timestamp').between(int(frm), int(to)),
        ScanIndexForward=True
    )
    return resp.get('Items', [])

def lambda_handler(event, context):
    # Parse query parameters
    params = event.get('queryStringParameters') or {}
    path = event.get('rawPath', '') or event.get('path', '')
    symbol = params.get('symbol', 'BTC')

    try:
        # /latest endpoint
        if path.endswith('/latest') or params.get('action') == 'latest':
            item = get_latest(symbol)
            body = item
        # /range endpoint
        else:
            frm = params.get('from')
            to = params.get('to')
            if not frm or not to:
                return {'statusCode':400, 'body': json.dumps({'error':'from and to timestamps required'})}
            items = get_range(symbol, frm, to)
            body = items

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps(body, default=decimal_default)
        }

    except Exception as e:
        return {'statusCode':500, 'body': json.dumps({'error': str(e)})}
