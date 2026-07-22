from NPC import NPC

def main():
    npc1 = NPC(
    "Goblin",
    {"type": "club", "damage": 10}
    )

    npc2 = npc1.clone()

    npc2.name = "Goblin Clone"
    npc2.weapon["damage"] = 20

    print(npc1)
    print(npc2)

if __name__=="__main__":
    main()