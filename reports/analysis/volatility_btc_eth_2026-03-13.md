# Phan Tich Bien Dong Gia BTC va ETH

**Ngay tao**: 2026-03-13
**Tac gia**: Quant Research Agent
**Yeu cau**: Phan tich su bien dong ve gia cua BTC, ETH theo thoi gian, xac dinh khi nao bien dong manh

---

## Executive Summary

Phan tich bien dong gia (volatility) cua Bitcoin (BTC) va Ethereum (ETH) trong 30 ngay qua (tu 2026-02-11 den 2026-03-13) cho thay ca hai tai san deu co cac khoang thoi gian bien dong manh dang ke. 

ETH co muc do bien dong cao hon BTC, voi trung binh volatility hang nam la 0.0341 so voi 0.0271 cua BTC. ETH cung co nhieu su kien bien dong manh hon (574 lan) so voi BTC (316 lan) trong cung khoang thoi gian. Dieu nay phu hop voi dac tinh thi truong cua ETH thuong bien dong manh hon BTC.

Thoi diem bien dong manh nhat cua ca hai tai san trung khop vao ngay 2026-03-02, voi BTC tang hon 4.9% va ETH tang hon 5.8% trong vong 1 gio. Day co the la phan ung voi mot tin tuc hoac su kien thi truong quan trong.

---

## Phuong Phap

### Nguon Du Lieu

| Dataset | Symbol | Interval | Period | Rows | Source |
|---------|--------|----------|--------|------|--------|
| BTCUSDT_1m_30d | BTCUSDT | 1m | 2026-02-11 - 2026-03-13 | 43,200 | Binance |
| ETHUSDT_1m_30d | ETHUSDT | 1m | 2026-02-11 - 2026-03-13 | 43,200 | Binance |

### Cach Tinh Toan

1. **Returns**: Tinh % thay doi gia tu candle truoc sang candle hien tai
2. **Volatility**: Standard deviation cua returns trong cua so 60 phut, annualized (nhan voi can bac hai cua 1440 - so phut trong ngay)
3. **ATR (Average True Range)**: Chi so bien dong trung binh trong 14 phut
4. **High Volatility Alerts**: Danh dau khi gia thay doi > 2.5% trong 1 gio

### Scripts Su Dung

| Script | Path | Params |
|--------|------|--------|
| binance_klines_collector | `scripts/collectors/binance_klines_collector.py` | `--symbols BTCUSDT ETHUSDT --interval 1m --days 30` |
| volatility_analysis | `scripts/analysis/volatility_analysis.py` | `--threshold 2.5 --window 60` |

---

## Ket Qua

### Tong Quan Bien Dong

| Metric | BTC | ETH |
|--------|-----|-----|
| Volatility trung binh (annualized) | 0.0271 | 0.0341 |
| Volatility cao nhat | 0.0965 | 0.1097 |
| ATR % trung binh | 0.0878% | 0.1124% |
| So lan bien dong manh (>2.5%/1h) | 316 | 574 |
| Lan tang manh | 193 | 380 |
| Lan giam manh | 123 | 194 |
| Bien dong lon nhat | +4.96% | +5.87% |
| Sut giam manh nhat | -4.03% | -4.67% |

### Top 5 Thoi Diem Bien Dong Manh Nhat

**BTC:**
1. 2026-03-02 15:23:00: TANG +4.96%
2. 2026-03-02 15:26:00: TANG +4.91%
3. 2026-03-02 15:27:00: TANG +4.89%
4. 2026-03-02 15:20:00: TANG +4.88%
5. 2026-03-02 15:24:00: TANG +4.82%

**ETH:**
1. 2026-03-02 15:20:00: TANG +5.87%
2. 2026-03-02 15:27:00: TANG +5.84%
3. 2026-03-02 15:23:00: TANG +5.78%
4. 2026-03-02 15:26:00: TANG +5.71%
5. 2026-03-02 15:24:00: TANG +5.59%

### Bieu Do Phan Tich

- BTC: `data/processed/volatility/BTCUSDT_volatility_chart.png`
- ETH: `data/processed/volatility/ETHUSDT_volatility_chart.png`

---

## Nhan Dinh Chinh

1. **ETH bien dong manh hon BTC**: Volatility trung binh cua ETH cao hon BTC khoang 25%, phu hop voi rui ro thuong thay cua altcoin so voi Bitcoin.

2. **Ngay 2026-03-02 la ngay bien dong cuc manh**: Ca BTC va ETH deu co cac dot tang gia manh trong cung khoang thoi gian, cho thay mot yeu to thi truong chung tac dong len ca hai.

3. **Xu huong tang chiem uu the**: Trong cac su kien bien dong manh, xu huong tang gia chiem ty le cao hon (BTC: 61%, ETH: 66%), phan anh xu huong thi truong tich cuc trong giai doan nay.

4. **Bien dong co the du doan duoc**: Cac dot bien dong manh thuong xay ra tap trung vao mot so thoi diem nhat dinh, cho phep thiet lap canh bao truoc.

---

## Han Che

- Chi su dung du lieu 1 phut, cac mau hinh khung thoi gian khac (5m, 15m, 1h) co the khac biet
- Nguong 2.5% duoc chon tuong doi, co the dieu chinh tuy muc tieu giao dich
- Phan tich chi dua tren gia va volume, chua xet cac yeu to co ban hoac tin tuc

---

## Co The Tai Tao (Reproducibility)

```bash
# Buoc 1: Thu thap du lieu
python scripts/collectors/binance_klines_collector.py --symbols BTCUSDT ETHUSDT --interval 1m --days 30 --output_dir data/raw/klines

# Buoc 2: Chay phan tich BTC
python scripts/analysis/volatility_analysis.py --input_file data/raw/klines/BTCUSDT_1m_30d.csv --symbol BTCUSDT --output_dir data/processed/volatility --threshold 2.5

# Buoc 3: Chay phan tich ETH
python scripts/analysis/volatility_analysis.py --input_file data/raw/klines/ETHUSDT_1m_30d.csv --symbol ETHUSDT --output_dir data/processed/volatility --threshold 2.5
```

**File du lieu dau vao:**
- `data/raw/klines/BTCUSDT_1m_30d.csv`
- `data/raw/klines/ETHUSDT_1m_30d.csv`

**File ket qua:**
- `data/processed/volatility/BTCUSDT_volatility.csv`
- `data/processed/volatility/BTCUSDT_high_volatility_alerts.csv`
- `data/processed/volatility/BTCUSDT_volatility_chart.png`
- `data/processed/volatility/ETHUSDT_volatility.csv`
- `data/processed/volatility/ETHUSDT_high_volatility_alerts.csv`
- `data/processed/volatility/ETHUSDT_volatility_chart.png`

---

## Cach Su Dung Canh Bao

File `*_high_volatility_alerts.csv` chua danh sach cac thoi diem bien dong manh. Ban co the:

1. Doc file nay de xem lich su cac su kien bien dong
2. Thiet lap gia tri threshold khac (mac dinh 2.5%) de dieu chinh do nhay canh bao
3. Su dung cac cot 'volatility_annualized' va 'atr_percent' de danh gia muc do rui ro

---

*Report generated by Quant Research Agent*
