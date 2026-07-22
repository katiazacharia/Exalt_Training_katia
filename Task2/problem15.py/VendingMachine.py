from IdleState import IdleState
from HasMoneyState import HasMoneyState

class VendingMachine:

    def __init__(self):
        self.idle_state= IdleState()
        self.has_money_state = HasMoneyState()

        self.state = self.idle_state

    def inser_coin(self):
        self.state.insert_coin(self)