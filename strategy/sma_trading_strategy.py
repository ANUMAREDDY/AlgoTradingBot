from cytoolz import sliding_window

from strategy.trading_strategy import TradingStrategy

class SMATradingStrategy(TradingStrategy):
    
    def __init__(self, s_window, l_window):
        self.__s_window = s_window
        self.__l_window = l_window
        super().__init__("SMA Trading Strategy")

    def generate_signal(self, price_data):

        if len(price_data[-self.__l_window:])< self.__l_window:
            return "Hold"

        short_avg = sum(price_data[-self.__s_window:])/self.__s_window
        long_avg = sum(price_data[-self.__l_window:]) / self.__l_window

        if short_avg < long_avg:
            return "Sell"
        elif short_avg > long_avg:
            return "Buy"
        else:
            return "Hold"

    @property
    def s_window(self):
        return self.__s_window

    @property
    def l_window(self):
        return self.__l_window

    