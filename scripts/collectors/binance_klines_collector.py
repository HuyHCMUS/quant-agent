#!/usr/bin/env python3
"""
Script: binance_klines_collector.py
Description: Thu thập dữ liệu klines (OHLCV) từ Binance API

Usage:
    python binance_klines_collector.py --symbols BTCUSDT ETHUSDT --interval 1m --days 90 --output_dir data/raw/klines

Inputs:
    --symbols: Danh sách symbols, cách nhau bởi dấu cách (vd: BTCUSDT ETHUSDT)
    --interval: Khung thởi gian (1m, 5m, 15m, 1h, 4h, 1d)
    --days: Số ngày dữ liệu cần lấy
    --output_dir: Thư mục lưu file CSV

Outputs:
    - {SYMBOL}_{interval}_{days}d.csv: File CSV chứa dữ liệu OHLCV
"""

import argparse
import requests
import pandas as pd
from pathlib import Path
from datetime import datetime, timedelta
import time


def fetch_klines(symbol, interval, start_time, end_time, limit=1000):
    """
    Fetch klines từ Binance API
    """
    url = "https://api.binance.com/api/v3/klines"
    
    params = {
        "symbol": symbol,
        "interval": interval,
        "startTime": start_time,
        "endTime": end_time,
        "limit": limit
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def collect_klines(symbol, interval, days, output_dir):
    """
    Thu thập dữ liệu klines cho một symbol
    """
    print(f"[INFO] Collecting {symbol} {interval} data for {days} days...")
    
    end_time = datetime.now()
    start_time = end_time - timedelta(days=days)
    
    all_klines = []
    current_start = int(start_time.timestamp() * 1000)
    end_timestamp = int(end_time.timestamp() * 1000)
    
    while current_start < end_timestamp:
        batch_end = min(current_start + (1000 * get_interval_ms(interval)), end_timestamp)
        
        try:
            klines = fetch_klines(symbol, interval, current_start, batch_end)
            if not klines:
                break
            all_klines.extend(klines)
            current_start = klines[-1][0] + 1  # Start from next candle
            print(f"[INFO] Fetched {len(klines)} candles, total: {len(all_klines)}")
            time.sleep(0.5)  # Rate limiting
        except Exception as e:
            print(f"[ERROR] Error fetching data: {e}")
            time.sleep(5)
            continue
    
    # Convert to DataFrame
    columns = [
        "open_time", "open", "high", "low", "close", "volume",
        "close_time", "quote_volume", "num_trades", "taker_buy_volume",
        "taker_buy_quote_volume", "ignore"
    ]
    
    df = pd.DataFrame(all_klines, columns=columns)
    
    # Convert numeric columns
    numeric_cols = ["open", "high", "low", "close", "volume", "quote_volume", 
                    "num_trades", "taker_buy_volume", "taker_buy_quote_volume"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Convert timestamps
    df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')
    df['close_time'] = pd.to_datetime(df['close_time'], unit='ms')
    
    # Save to CSV
    output_path = output_dir / f"{symbol}_{interval}_{days}d.csv"
    df.to_csv(output_path, index=False)
    
    print(f"[OK] Saved {len(df)} rows to {output_path}")
    return len(df)


def get_interval_ms(interval):
    """
    Convert interval string to milliseconds
    """
    mapping = {
        "1m": 60 * 1000,
        "5m": 5 * 60 * 1000,
        "15m": 15 * 60 * 1000,
        "1h": 60 * 60 * 1000,
        "4h": 4 * 60 * 60 * 1000,
        "1d": 24 * 60 * 60 * 1000
    }
    return mapping.get(interval, 60 * 1000)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--symbols", nargs="+", required=True, 
                        help="Danh sach symbols (vd: BTCUSDT ETHUSDT)")
    parser.add_argument("--interval", default="1m",
                        help="Khung thoi gian (1m, 5m, 15m, 1h, 4h, 1d)")
    parser.add_argument("--days", type=int, default=90,
                        help="So ngay du lieu can lay")
    parser.add_argument("--output_dir", required=True,
                        help="Thu muc luu file CSV")
    
    args = parser.parse_args()
    
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    results = {}
    for symbol in args.symbols:
        try:
            row_count = collect_klines(symbol, args.interval, args.days, output_dir)
            results[symbol] = row_count
        except Exception as e:
            print(f"[ERROR] Failed to collect {symbol}: {e}")
            results[symbol] = 0
    
    # Summary
    print("\n" + "=" * 50)
    print("COLLECTION SUMMARY")
    print("=" * 50)
    for symbol, count in results.items():
        print(f"{symbol}: {count} rows")


if __name__ == "__main__":
    main()
