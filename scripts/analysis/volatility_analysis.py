#!/usr/bin/env python3
"""
Script: volatility_analysis.py
Description: Phan tich bien dong gia (volatility) va xac dinh cac khoang thoi gian bien dong manh

Usage:
    python volatility_analysis.py --input_file data/raw/klines/BTCUSDT_1m_30d.csv --symbol BTCUSDT --output_dir data/processed/volatility

Inputs:
    --input_file: Path to input klines CSV
    --symbol: Ten symbol (BTCUSDT, ETHUSDT, ...)
    --output_dir: Thu muc luu ket qua
    --window: Kich thuoc cua so tinh volatility (mac dinh: 60 phut)
    --threshold: Nguong phan tram de danh dau bien dong manh (mac dinh: 2.5%)

Outputs:
    - {symbol}_volatility.csv: Du lieu volatility chi tiet
    - {symbol}_high_volatility_alerts.csv: Danh sach canh bao bien dong manh
    - {symbol}_volatility_chart.png: Bieu do gia va volatility
"""

import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime


def calculate_returns(df):
    """Tinh toan returns tu gia close"""
    df['returns'] = df['close'].pct_change()
    return df


def calculate_volatility(df, window=60):
    """
    Tinh rolling volatility (standard deviation of returns)
    window: so phut (mac dinh 60 = 1 gio)
    """
    df['volatility'] = df['returns'].rolling(window=window).std() * np.sqrt(1440)  # Annualized
    return df


def calculate_atr(df, window=14):
    """
    Tinh Average True Range (ATR)
    """
    high_low = df['high'] - df['low']
    high_close = np.abs(df['high'] - df['close'].shift())
    low_close = np.abs(df['low'] - df['close'].shift())
    
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = np.max(ranges, axis=1)
    
    df['atr'] = true_range.rolling(window=window).mean()
    df['atr_percent'] = (df['atr'] / df['close']) * 100
    return df


def identify_high_volatility_periods(df, threshold=2.5):
    """
    Xac dinh cac khoang thoi gian bien dong manh
    threshold: nguong % thay doi gia trong 1h
    """
    # Tinh % thay doi gia trong 1h (60 phut)
    df['price_change_1h'] = df['close'].pct_change(periods=60) * 100
    
    # Danh dau cac diem bien dong manh
    df['high_volatility'] = np.abs(df['price_change_1h']) >= threshold
    
    return df


def generate_alerts(df, symbol, threshold):
    """
    Tao danh sach canh bao bien dong manh
    """
    alerts = []
    
    high_vol_df = df[df['high_volatility'] == True].copy()
    
    for idx, row in high_vol_df.iterrows():
        direction = "TANG" if row['price_change_1h'] > 0 else "GIAM"
        alerts.append({
            'timestamp': row['open_time'],
            'symbol': symbol,
            'direction': direction,
            'price_change_1h_pct': round(row['price_change_1h'], 2),
            'close_price': round(row['close'], 2),
            'volatility_annualized': round(row['volatility'], 4) if pd.notna(row['volatility']) else None,
            'atr_percent': round(row['atr_percent'], 4) if pd.notna(row['atr_percent']) else None
        })
    
    return pd.DataFrame(alerts)


def create_visualization(df, symbol, output_path):
    """
    Tao bieu do gia va volatility
    """
    fig, axes = plt.subplots(3, 1, figsize=(14, 12))
    
    # Lay mau du lieu de ve (moi 10 phut 1 diem de file khong qua nang)
    plot_df = df.iloc[::10].copy()
    
    # 1. Gia close
    axes[0].plot(plot_df['open_time'], plot_df['close'], label='Close Price', color='blue', linewidth=1)
    axes[0].set_title(f'{symbol} - Price & Volatility Analysis', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('Price (USDT)')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # 2. Returns
    axes[1].plot(plot_df['open_time'], plot_df['returns'] * 100, label='Returns %', color='green', linewidth=0.5, alpha=0.7)
    axes[1].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    axes[1].set_ylabel('Returns (%)')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    # 3. Volatility & ATR
    ax3_vol = axes[2]
    ax3_atr = axes[2].twinx()
    
    ax3_vol.plot(plot_df['open_time'], plot_df['volatility'], label='Volatility (Annualized)', color='red', linewidth=1)
    ax3_atr.plot(plot_df['open_time'], plot_df['atr_percent'], label='ATR %', color='orange', linewidth=1, linestyle='--')
    
    ax3_vol.set_ylabel('Volatility (Annualized)', color='red')
    ax3_atr.set_ylabel('ATR %', color='orange')
    ax3_vol.set_xlabel('Time')
    
    # Danh dau cac diem bien dong manh
    high_vol_points = plot_df[plot_df['high_volatility'] == True]
    if len(high_vol_points) > 0:
        axes[0].scatter(high_vol_points['open_time'], high_vol_points['close'], 
                        color='red', s=20, alpha=0.6, label=f'High Vol (>{2.5}%)', zorder=5)
        axes[0].legend()
    
    # Legends
    lines1, labels1 = ax3_vol.get_legend_handles_labels()
    lines2, labels2 = ax3_atr.get_legend_handles_labels()
    ax3_vol.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    ax3_vol.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Chart saved to {output_path}")


def print_summary_stats(df, symbol, alerts_df, threshold):
    """
    In thong ke tom tat
    """
    print("\n" + "=" * 60)
    print(f"VOLATILITY ANALYSIS SUMMARY - {symbol}")
    print("=" * 60)
    
    print(f"\n[Data Range]")
    print(f"  From: {df['open_time'].min()}")
    print(f"  To:   {df['open_time'].max()}")
    print(f"  Total candles: {len(df)}")
    
    print(f"\n[Price Statistics]")
    print(f"  Open:  {df['close'].iloc[0]:.2f}")
    print(f"  High:  {df['high'].max():.2f}")
    print(f"  Low:   {df['low'].min():.2f}")
    print(f"  Close: {df['close'].iloc[-1]:.2f}")
    print(f"  Total change: {((df['close'].iloc[-1] / df['close'].iloc[0]) - 1) * 100:.2f}%")
    
    print(f"\n[Volatility Statistics]")
    print(f"  Mean volatility: {df['volatility'].mean():.4f}")
    print(f"  Max volatility:  {df['volatility'].max():.4f}")
    print(f"  Mean ATR %:      {df['atr_percent'].mean():.4f}%")
    
    print(f"\n[High Volatility Alerts (> {threshold}% in 1h)]")
    print(f"  Total alerts: {len(alerts_df)}")
    
    if len(alerts_df) > 0:
        up_moves = len(alerts_df[alerts_df['direction'] == 'TANG'])
        down_moves = len(alerts_df[alerts_df['direction'] == 'GIAM'])
        print(f"  Up moves:   {up_moves}")
        print(f"  Down moves: {down_moves}")
        print(f"\n  Largest move: {alerts_df['price_change_1h_pct'].abs().max():.2f}%")
        
        # Top 5 largest moves
        print(f"\n  Top 5 Largest Moves:")
        top5 = alerts_df.nlargest(5, 'price_change_1h_pct')
        for idx, row in top5.iterrows():
            print(f"    {row['timestamp']}: {row['direction']} {row['price_change_1h_pct']:.2f}%")
        
        print(f"\n  Top 5 Largest Drops:")
        bottom5 = alerts_df.nsmallest(5, 'price_change_1h_pct')
        for idx, row in bottom5.iterrows():
            print(f"    {row['timestamp']}: {row['direction']} {row['price_change_1h_pct']:.2f}%")
    
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--input_file", required=True,
                        help="Path to input klines CSV")
    parser.add_argument("--symbol", required=True,
                        help="Ten symbol (BTCUSDT, ETHUSDT, ...)")
    parser.add_argument("--output_dir", required=True,
                        help="Thu muc luu ket qua")
    parser.add_argument("--window", type=int, default=60,
                        help="Kich thuoc cua so tinh volatility (phut, mac dinh: 60)")
    parser.add_argument("--threshold", type=float, default=2.5,
                        help="Nguong %% de danh dau bien dong manh (mac dinh: 2.5%%)")
    
    args = parser.parse_args()
    
    # Tao output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Doc du lieu
    print(f"[INFO] Reading data from {args.input_file}")
    df = pd.read_csv(args.input_file)
    df['open_time'] = pd.to_datetime(df['open_time'])
    
    # Tinh toan cac metrics
    print("[INFO] Calculating returns and volatility...")
    df = calculate_returns(df)
    df = calculate_volatility(df, window=args.window)
    df = calculate_atr(df)
    df = identify_high_volatility_periods(df, threshold=args.threshold)
    
    # Tao canh bao
    print("[INFO] Generating alerts...")
    alerts_df = generate_alerts(df, args.symbol, args.threshold)
    
    # Luu ket qua
    volatility_file = output_dir / f"{args.symbol}_volatility.csv"
    df.to_csv(volatility_file, index=False)
    print(f"[OK] Volatility data saved to {volatility_file}")
    
    alerts_file = output_dir / f"{args.symbol}_high_volatility_alerts.csv"
    alerts_df.to_csv(alerts_file, index=False)
    print(f"[OK] Alerts saved to {alerts_file}")
    
    # Tao bieu do
    print("[INFO] Creating visualization...")
    chart_file = output_dir / f"{args.symbol}_volatility_chart.png"
    create_visualization(df, args.symbol, chart_file)
    
    # In thong ke
    print_summary_stats(df, args.symbol, alerts_df, args.threshold)


if __name__ == "__main__":
    main()
