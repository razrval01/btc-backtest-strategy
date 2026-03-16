import backtrader as bt
import datetime

class SimpleStrategy(bt.Strategy):
    def log(self, txt):
        dt = self.datas[0].datetime.date(0)
        print(f'{dt} {txt}')

    def __init__(self):
        self.close = self.datas[0].close
        self.sma3 = bt.indicators.SimpleMovingAverage(self.datas[0], period=3)

    def next(self):
        if not self.position:
            if self.close[0] > self.sma3[0]:
                self.log(f'БАЙ по цене {self.close[0]:.2f}')
                self.buy()
        else:
            if self.close[0] < self.sma3[0]:
                self.log(f'ПРОДАЖА по цене {self.close[0]:.2f}')
                self.sell()

# Загружаем данные через ccxt
import ccxt
import pandas as pd

exchange = ccxt.binance()
ohlcv = exchange.fetch_ohlcv('BTC/USDT', timeframe='1d', limit=100)
df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
df.set_index('timestamp', inplace=True)

# Запускаем backtrader
cerebro = bt.Cerebro()
cerebro.addstrategy(SimpleStrategy)

data = bt.feeds.PandasData(dataname=df)
cerebro.adddata(data)

cerebro.broker.setcash(10000)
cerebro.addsizer(bt.sizers.PercentSizer, percents=10)

print(f'Стартовый капитал: ${cerebro.broker.getvalue():.2f}')
cerebro.run()
print(f'Итоговый капитал: ${cerebro.broker.getvalue():.2f}')
