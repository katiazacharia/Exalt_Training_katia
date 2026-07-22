from User import User
from Order import Order
from OrderFacade import OrderFacade

def main():
    user = User(1, "katia")
    order = Order(1001, user)

    facade = OrderFacade()

    facade.place_order(order)
    facade.undo_order()
    facade.redo_order()

if __name__ == "__main__":
    main()