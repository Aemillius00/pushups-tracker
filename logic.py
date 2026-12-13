class CoinsManager:
    def __init__(self, start_coins=0):
        self.coins = start_coins

    def add_coins(self,text):
        clean_text = text.strip()
        if clean_text.isdigit():
            self.coins += int(clean_text)
            return True
        return False

    def try_spend_coin(self):
        if self.coins > 0:
            self.coins -= 1
            return True
        return False

