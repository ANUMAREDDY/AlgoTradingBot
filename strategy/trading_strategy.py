
class TradingStrategy:

    def __init__(self, name):
        self.__name= name

    def generate_signal(self, price_data):
        return "Hold"

    @property
    def name(self):
        return self.__name