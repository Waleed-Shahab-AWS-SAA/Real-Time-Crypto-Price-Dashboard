import os
import time
import json
import urllib.request
import urllib.error
import boto3
from decimal import Decimal

dynamodb = boto3.client('dynamodb')

TABLE = os.environ.get('TABLE_NAME', 'crypto_prices')
SYMBOL = os.environ.get('SYMBOL', 'BTC')
PRICE_API = os.environ.get('PRICE_API')
SOURCE = os.environ.get('SOURCE', 'coingecko')
TTL_DAYS = int(os.environ.get('TTL_DAYS', '7'))

def fetch_price():
    print(f"Fetching price from API: {PRICE_API}")  # ADDED
    req = urllib.request.Request(PRICE_API, headers={'User-Agent': 'aws-lambda/1.0'})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode())

def to_number_str(v):
    return str(Decimal(str(v)))

def lambda_handler(event, context):
    print("Lambda started")  # ADDED

    if not PRICE_API:
        print("ERROR: PRICE_API is missing in environment variables!")  # ADDED
        raise Exception("PRICE_API missing")

    ts = int(time.time())

    try:
        data = fetch_price()
        print(f"API Response: {data}")  # ADDED

        btc = data.get('bitcoin', {})
        price = btc.get('usd')
        market_cap = btc.get('usd_market_cap')
        vol24 = btc.get('usd_24h_vol')

        if price is None:
            print("ERROR: API returned no price")  # ADDED
            raise Exception("No price in response")

        ttl_value = ts + TTL_DAYS * 86400

        item = {
            'symbol': {'S': SYMBOL},
            'timestamp': {'N': str(ts)},
            'price_usd': {'N': to_number_str(price)},
            'market_cap': {'N': to_number_str(market_cap) if market_cap else '0'},
            'volume_24h': {'N': to_number_str(vol24) if vol24 else '0'},
            'source': {'S': SOURCE},
            'ttl': {'N': str(ttl_value)}
        }

        print(f"Writing to DynamoDB table {TABLE}: {item}")  # ADDED

        dynamodb.put_item(TableName=TABLE, Item=item)

        print("Write successful!")  # ADDED
        return {'status': 'ok', 'timestamp': ts}

    except Exception as e:
        print("ERROR:", str(e))  # ADDED
        raise
