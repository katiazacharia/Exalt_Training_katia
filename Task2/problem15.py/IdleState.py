from State import State
class IdleState(State):

    def insert_coin(self, machine):
        print("coin inserted")
        machine.state = machine.has_money_state