"""Read-only Kalshi BTC perps quote polling into an OPEN Excel workbook on Mac/Windows."""
import argparse
import datetime as dt
import json
import time
import urllib.request
from decimal import Decimal
from pathlib import Path

HOSTS = {'production': 'https://external-api-read.kalshi.com', 'demo': 'https://external-api-read.demo.kalshi.co'}

def quote(ticker, environment):
    url = HOSTS[environment] + '/trade-api/v2/margin/markets/' + ticker
    request = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(request, timeout=15) as response:
        market = json.load(response)['market']
    if market.get('ticker') != ticker:
        raise ValueError('Ticker mismatch')
    price = float(Decimal(str(market['price'])))
    size = float(Decimal(str(market['contract_size'])))
    multiplier = float(Decimal(str(market['underlying_multiplier'])))
    if min(price, size, multiplier) <= 0:
        raise ValueError('Invalid price or contract specifications')
    def optional(field):
        value = market.get(field)
        return float(Decimal(str(value))) if value is not None else None
    return [dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'), ticker,
            market.get('status', ''), price, price/(size*multiplier), optional('bid'),
            optional('ask'), size, multiplier]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workbook', default='Kalshi_BTC_Perps_Mac_Windows_Live.xlsx')
    parser.add_argument('--ticker', default=None)
    parser.add_argument('--environment', choices=HOSTS, default='production')
    parser.add_argument('--seconds', type=int, default=15)
    parser.add_argument('--once', action='store_true')
    args = parser.parse_args()
    if not 5 <= args.seconds <= 3600:
        parser.error('Polling interval must be 5 to 3600 seconds')
    path = Path(args.workbook).resolve()
    if not path.exists():
        parser.error('Workbook not found: ' + str(path))
    import xlwings as xw
    book = xw.Book(str(path))
    sheet = book.sheets['Live Quotes']
    ticker = (args.ticker or str(book.sheets['Setup'].range('B4').value or '')).strip()
    if ticker == 'ENTER_EXACT_BTC_PERPS_TICKER' or not ticker:
        parser.error('Enter your exact Kalshi BTC perps ticker in Setup!B4')
    if not ticker.isascii() or not all(ch.isalnum() or ch in '-_' for ch in ticker):
        parser.error('Invalid ticker characters')
    print('Read-only Kalshi quote bridge. Ctrl+C to stop. No orders placed.', flush=True)
    while True:
        try:
            row = quote(ticker, args.environment)
            sheet.range('A2').value = [row]
            sheet.range('K2').value = 'CONNECTED'
            print(row[0], ticker, 'BTC equivalent', row[4], flush=True)
        except Exception as error:
            # Fail closed: never display an old quote as if it were live.
            sheet.range('E2').value = None
            sheet.range('K2').value = 'FEED ERROR: ' + str(error)[:120]
            print('Feed error:', error, flush=True)
        if args.once:
            break
        time.sleep(args.seconds)

if __name__ == '__main__':
    main()
