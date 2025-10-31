
from strategy.trading_strategy import TradingStrategy
from strategy.sma_trading_strategy import SMATradingStrategy

if __name__=="__main__":

    price_data = [1,2,3,5.4,5,6,7,5,8,9,10]

    strategy = SMATradingStrategy(3,5)
    print(strategy.generate_signal(price_data))
    print(strategy.name)
