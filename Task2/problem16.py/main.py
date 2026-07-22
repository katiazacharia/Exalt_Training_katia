from ChatRoom import ChatRoom
from User import User


def main():
    chat = ChatRoom()

    katia = User("Katia", chat)
    basel = User("basel", chat)
    yousef = User("yusef" , chat)

    chat.add_user(katia)
    chat.add_user(basel)
    chat.add_user(yousef)

    katia.send("helloooo")


main()