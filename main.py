"""
LEGENDS OF THE FORGOTTEN REALM
A command-line RPG major project based on the assignment specification.

Run:
    python legends_of_the_forgotten_realm.py

Save files are stored as JSON in realm_save.json.
"""

import json
import os
import random
import time

SAVE_FILE = "realm_save.json"
MAX_LEVEL = 100

CLASSES = ("Warrior", "Mage", "Archer", "Assassin")

CLASS_STATS = {
    "Warrior":  {"hp": 160, "mana": 55,  "attack": 24, "defense": 18, "crit": 8},
    "Mage":     {"hp": 105, "mana": 150, "attack": 30, "defense": 8,  "crit": 12},
    "Archer":   {"hp": 125, "mana": 90,  "attack": 25, "defense": 12, "crit": 18},
    "Assassin": {"hp": 100, "mana": 100, "attack": 32, "defense": 7,  "crit": 25},
}

RARITIES = {
    "Common":    {"multiplier": 1.0, "crit": 0,  "price": 20,   "chance": 50.0},
    "Uncommon":  {"multiplier": 1.1, "crit": 2,  "price": 45,   "chance": 25.0},
    "Rare":      {"multiplier": 1.3, "crit": 5,  "price": 100,  "chance": 15.0},
    "Super Rare":{"multiplier": 1.5, "crit": 8,  "price": 220,  "chance": 6.0},
    "Epic":      {"multiplier": 1.8, "crit": 12, "price": 450,  "chance": 3.0},
    "Mythical":  {"multiplier": 2.2, "crit": 18, "price": 900,  "chance": 0.9},
    "Legendary": {"multiplier": 2.8, "crit": 25, "price": 1800, "chance": 0.1},
}

WEAPONS = [
    {"name":"Wooden Sword","rank":"Common","damage":4,"price":20,"level":1},
    {"name":"Rusty Axe","rank":"Common","damage":5,"price":22,"level":1},
    {"name":"Training Bow","rank":"Common","damage":4,"price":20,"level":1},
    {"name":"Apprentice Wand","rank":"Common","damage":5,"price":24,"level":1},
    {"name":"Iron Sword","rank":"Uncommon","damage":8,"price":55,"level":3},
    {"name":"Steel Axe","rank":"Uncommon","damage":9,"price":60,"level":3},
    {"name":"Long Bow","rank":"Rare","damage":13,"price":120,"level":5},
    {"name":"Moon Staff","rank":"Rare","damage":12,"price":125,"level":5},
    {"name":"Crystal Blade","rank":"Super Rare","damage":18,"price":240,"level":10},
    {"name":"Shadow Dagger","rank":"Super Rare","damage":20,"price":250,"level":10},
    {"name":"Lightning Bow","rank":"Super Rare","damage":18,"price":245,"level":10},
    {"name":"Flame Sword","rank":"Epic","damage":27,"price":500,"level":20},
    {"name":"Ice Spear","rank":"Epic","damage":26,"price":510,"level":20},
    {"name":"Thunder Hammer","rank":"Epic","damage":30,"price":550,"level":20},
    {"name":"Phoenix Blade","rank":"Mythical","damage":40,"price":1000,"level":35},
    {"name":"Demon Slayer","rank":"Mythical","damage":44,"price":1100,"level":35},
    {"name":"Celestial Staff","rank":"Mythical","damage":42,"price":1080,"level":35},
    {"name":"Dragon King's Sword","rank":"Legendary","damage":60,"price":2000,"level":50},
    {"name":"Blade of Eternity","rank":"Legendary","damage":65,"price":2200,"level":60},
    {"name":"Bow of the Gods","rank":"Legendary","damage":62,"price":2150,"level":60},
]

ARMORS = [
    {"name":"Traveler Set","rank":"Common","defense":3,"hp":10,"mana":5,"crit_resist":1,"price":25,"level":1},
    {"name":"Leather Set","rank":"Common","defense":4,"hp":12,"mana":4,"crit_resist":1,"price":30,"level":1},
    {"name":"Scout Set","rank":"Uncommon","defense":6,"hp":18,"mana":8,"crit_resist":2,"price":65,"level":3},
    {"name":"Iron Guard Set","rank":"Rare","defense":10,"hp":25,"mana":10,"crit_resist":4,"price":130,"level":5},
    {"name":"Ranger Set","rank":"Rare","defense":9,"hp":20,"mana":15,"crit_resist":5,"price":135,"level":5},
    {"name":"Crystal Set","rank":"Super Rare","defense":14,"hp":35,"mana":20,"crit_resist":7,"price":260,"level":10},
    {"name":"Shadow Set","rank":"Super Rare","defense":13,"hp":30,"mana":25,"crit_resist":9,"price":270,"level":10},
    {"name":"Flameguard Set","rank":"Epic","defense":19,"hp":50,"mana":25,"crit_resist":12,"price":520,"level":20},
    {"name":"Frostwarden Set","rank":"Epic","defense":20,"hp":45,"mana":35,"crit_resist":13,"price":540,"level":20},
    {"name":"Phoenix Set","rank":"Mythical","defense":27,"hp":70,"mana":45,"crit_resist":18,"price":1050,"level":35},
    {"name":"Demon Lord Set","rank":"Mythical","defense":30,"hp":80,"mana":35,"crit_resist":20,"price":1150,"level":40},
    {"name":"Eternal Dragon Set","rank":"Legendary","defense":40,"hp":110,"mana":60,"crit_resist":30,"price":2200,"level":60},
]

POTIONS = {
    "Small Health Potion": {"type":"health","value":35,"price":20},
    "Health Potion": {"type":"health","value":60,"price":35},
    "Large Health Potion": {"type":"health","value":100,"price":60},
    "Greater Health Potion": {"type":"health","value":160,"price":95},
    "Small Mana Potion": {"type":"mana","value":30,"price":20},
    "Mana Potion": {"type":"mana","value":55,"price":35},
    "Large Mana Potion": {"type":"mana","value":90,"price":60},
    "Greater Mana Potion": {"type":"mana","value":140,"price":95},
    "Mixed Potion": {"type":"mixed","value":35,"price":55},
    "Greater Mixed Potion": {"type":"mixed","value":75,"price":110},
    "Attack Tonic": {"type":"buff_attack","value":8,"price":65},
    "Greater Attack Tonic": {"type":"buff_attack","value":15,"price":120},
    "Defense Elixir": {"type":"buff_defense","value":8,"price":65},
    "Greater Defense Elixir": {"type":"buff_defense","value":15,"price":120},
    "Critical Focus": {"type":"buff_crit","value":10,"price":100},
}

SKILLS = {
    "Warrior": [
        {"name":"Slash","cost":10,"power":2.0},
        {"name":"Shield Bash","cost":15,"power":2.2},
        {"name":"Rage","cost":25,"power":3.0},
        {"name":"Earthquake","cost":40,"power":4.0},
    ],
    "Mage": [
        {"name":"Fireball","cost":10,"power":2.0},
        {"name":"Ice Blast","cost":15,"power":2.4},
        {"name":"Thunder Strike","cost":25,"power":3.2},
        {"name":"Meteor","cost":40,"power":4.5},
    ],
    "Archer": [
        {"name":"Multi Shot","cost":10,"power":2.0},
        {"name":"Poison Arrow","cost":15,"power":2.3},
        {"name":"Explosive Arrow","cost":25,"power":3.2},
        {"name":"Sniper Shot","cost":40,"power":4.5},
    ],
    "Assassin": [
        {"name":"Backstab","cost":10,"power":2.2},
        {"name":"Smoke Bomb","cost":15,"power":2.4},
        {"name":"Shadow Strike","cost":25,"power":3.4},
        {"name":"Instant Kill","cost":40,"power":5.0},
    ],
}

ENEMY_NAMES = [
    "Goblin","Wolf","Slime","Zombie","Skeleton",
    "Orc","Bandit","Troll","Dark Archer","Giant Spider",
    "Vampire","Werewolf","Necromancer","Ice Golem","Fire Demon",
    "Sand Wraith","Desert Scorpion","Mummy","Stone Guardian","Cursed Knight",
    "Lava Beast","Ash Dragon","Frost Wolf","Ice Witch","Frozen Giant",
    "Sky Harpy","Storm Elemental","Celestial Guard","Void Stalker","Demon Hound"
]

BOSSES = {
    10:"Goblin King", 20:"Forest Guardian", 30:"Ancient Golem",
    40:"Vampire Lord", 50:"Dragon Rider", 60:"Demon General",
    70:"Ice Titan", 80:"Shadow Emperor", 90:"Celestial Dragon",
    100:"Ancient Demon King"
}

REGIONS = [
    "Village","Forest","Cave","Desert","Ruins",
    "Castle","Volcano","Frozen Mountain","Sky Temple","Demon Realm"
]


def ask_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print("Enter a number of at least", minimum)
                continue
            if maximum is not None and value > maximum:
                print("Enter a number no greater than", maximum)
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def make_player():
    name = input("Enter Player Name: ").strip() or "Hero"

    print("\nChoose Your Class")
    for i, class_name in enumerate(CLASSES, 1):
        print(f"{i}. {class_name}")

    selected = CLASSES[ask_int("Choose your class (1-4): ", 1, 4) - 1]
    stats = CLASS_STATS[selected]

    starter = {
        "Warrior":"Wooden Sword",
        "Mage":"Apprentice Wand",
        "Archer":"Training Bow",
        "Assassin":"Rusty Axe"
    }[selected]

    player = {
        "name":name,
        "class":selected,
        "level":1,
        "exp":0,
        "hp":stats["hp"],
        "max_hp":stats["hp"],
        "mana":stats["mana"],
        "max_mana":stats["mana"],
        "attack":stats["attack"],
        "defense":stats["defense"],
        "crit_chance":stats["crit"],
        "crit_damage":1.75,
        "gold":100,
        "weapon":starter,
        "armor":None,
        "potions":{name:0 for name in POTIONS},
        "inventory":{
            "weapons":[starter],
            "armors":[],
            "materials":[],
            "quest_items":[]
        },
        "enemies_defeated":0,
        "bosses_defeated":0,
        "unlocked_region":0,
        "play_time_seconds":0,
        "buff_attack":0,
        "buff_defense":0,
        "buff_crit":0,
        "defeated_boss_levels":[],
        "collected_rare_items":[]
    }

    return player


def weapon_record(name):
    return next((w for w in WEAPONS if w["name"] == name), None)


def armor_record(name):
    return next((a for a in ARMORS if a["name"] == name), None)


def equipped_weapon(player):
    return weapon_record(player["weapon"]) or {
        "damage":0,
        "rank":"Common",
        "name":"Unarmed"
    }


def equipped_armor(player):
    return armor_record(player["armor"]) if player.get("armor") else None


def show_stats(player):
    print("\n========== HERO STATS ==========")

    fields = [
        ("Name","name"),
        ("Class","class"),
        ("Level","level"),
        ("EXP","exp"),
        ("HP","hp"),
        ("Max HP","max_hp"),
        ("Mana","mana"),
        ("Max Mana","max_mana"),
        ("Attack","attack"),
        ("Defense","defense"),
        ("Critical Chance","crit_chance"),
        ("Gold","gold"),
        ("Weapon","weapon"),
        ("Armor","armor"),
        ("Enemies Defeated","enemies_defeated"),
        ("Bosses Defeated","bosses_defeated")
    ]

    for label, key in fields:
        print(f"{label}: {player.get(key)}")

    print("Potions:", sum(player["potions"].values()))
    print("Region:", REGIONS[player["unlocked_region"]])
    print("================================")


def total_attack(player):
    return (
        player["attack"]
        + equipped_weapon(player)["damage"]
        + player.get("buff_attack", 0)
    )


def total_defense(player):
    armor = equipped_armor(player)
    return (
        player["defense"]
        + (armor["defense"] if armor else 0)
        + player.get("buff_defense", 0)
    )


def total_crit(player):
    weapon = equipped_weapon(player)
    rarity_bonus = RARITIES[weapon["rank"]]["crit"]
    armor = equipped_armor(player)
    resistance = armor["crit_resist"] if armor else 0

    return min(
        75,
        max(
            0,
            player["crit_chance"]
            + rarity_bonus
            + player.get("buff_crit", 0)
            - resistance
        )
    )


def level_up(player):
    while (
        player["level"] < MAX_LEVEL
        and player["exp"] >= player["level"] * 50
    ):
        needed = player["level"] * 50
        player["exp"] -= needed
        player["level"] += 1
        player["max_hp"] += 20
        player["hp"] = player["max_hp"]
        player["max_mana"] += 10
        player["mana"] = player["max_mana"]
        player["attack"] += 3
        player["defense"] += 2

        print(f"\nLEVEL UP! You are now level {player['level']}!")

        if player["level"] % 5 == 0:
            print("A new class skill tier is unlocked!")

        if player["level"] in BOSSES:
            print("A powerful boss blocks your progress.")

    if player["level"] >= MAX_LEVEL:
        player["level"] = MAX_LEVEL
        player["exp"] = 0

def use_potion(player, battle_mode=False):
    available = [
        (name, count)
        for name, count in player["potions"].items()
        if count > 0
    ]

    if not available:
        print("You have no potions.")
        return False

    print("\nPotions:")
    for i, (name, count) in enumerate(available, 1):
        print(f"{i}. {name} x{count}")

    print("0. Cancel")
    choice = ask_int("Choose potion: ", 0, len(available))

    if choice == 0:
        return False

    name = available[choice - 1][0]
    potion = POTIONS[name]
    player["potions"][name] -= 1

    kind = potion["type"]
    value = potion["value"]

    if kind == "health":
        player["hp"] = min(player["max_hp"], player["hp"] + value)
        print(
            f"{name} restored HP. "
            f"HP: {player['hp']}/{player['max_hp']}"
        )

    elif kind == "mana":
        player["mana"] = min(
            player["max_mana"],
            player["mana"] + value
        )
        print(
            f"{name} restored Mana. "
            f"Mana: {player['mana']}/{player['max_mana']}"
        )

    elif kind == "mixed":
        player["hp"] = min(player["max_hp"], player["hp"] + value)
        player["mana"] = min(
            player["max_mana"],
            player["mana"] + value
        )
        print("HP and Mana restored.")

    elif kind == "buff_attack":
        player["buff_attack"] += value
        print("Attack increased for the next battle.")

    elif kind == "buff_defense":
        player["buff_defense"] += value
        print("Defense increased for the next battle.")

    elif kind == "buff_crit":
        player["buff_crit"] += value
        print("Critical chance increased for the next battle.")

    return True


def inventory_menu(player):
    while True:
        inv = player["inventory"]

        print("\n========== INVENTORY ==========")
        print("1. View Weapons")
        print("2. Equip Weapon")
        print("3. Unequip Weapon")
        print("4. View Armor")
        print("5. Equip Armor")
        print("6. Unequip Armor")
        print("7. Use Potion")
        print("8. Drop Item")
        print("9. Sell Item")
        print("10. Materials / Quest Items")
        print("0. Back")

        choice = ask_int("Choose: ", 0, 10)

        if choice == 0:
            return

        elif choice == 1:
            print("Weapons:", ", ".join(inv["weapons"]) or "None")
            print("Equipped:", player["weapon"])

        elif choice == 2:
            if not inv["weapons"]:
                print("No weapons.")
                continue

            for i, name in enumerate(inv["weapons"], 1):
                print(f"{i}. {name}")

            i = ask_int(
                "Equip which weapon (0 cancel): ",
                0,
                len(inv["weapons"])
            )

            if i:
                player["weapon"] = inv["weapons"][i - 1]
                print("Equipped", player["weapon"])

        elif choice == 3:
            player["weapon"] = None
            print("Weapon unequipped.")

        elif choice == 4:
            print("Armor:", ", ".join(inv["armors"]) or "None")
            print("Equipped:", player["armor"])

        elif choice == 5:
            if not inv["armors"]:
                print("No armor.")
                continue

            for i, name in enumerate(inv["armors"], 1):
                print(f"{i}. {name}")

            i = ask_int(
                "Equip which armor (0 cancel): ",
                0,
                len(inv["armors"])
            )

            if i:
                player["armor"] = inv["armors"][i - 1]
                print("Equipped", player["armor"])

        elif choice == 6:
            player["armor"] = None
            print("Armor unequipped.")

        elif choice == 7:
            use_potion(player)

        elif choice in (8, 9):
            items = [
                ("weapon", name)
                for name in inv["weapons"]
                if name != player["weapon"]
            ]

            items += [
                ("armor", name)
                for name in inv["armors"]
                if name != player["armor"]
            ]

            if not items:
                print("No unequipped gear available.")
                continue

            for i, (kind, name) in enumerate(items, 1):
                print(f"{i}. {name} ({kind})")

            i = ask_int("Select item (0 cancel): ", 0, len(items))

            if not i:
                continue

            kind, name = items[i - 1]

            if kind == "weapon":
                inv["weapons"].remove(name)
                record = weapon_record(name)
            else:
                inv["armors"].remove(name)
                record = armor_record(name)

            if choice == 9:
                price = record["price"] // 2 if record else 5
                player["gold"] += price
                print(f"Sold {name} for {price} gold.")
            else:
                print("Dropped", name)

        elif choice == 10:
            print("Materials:", inv["materials"])
            print("Quest items:", inv["quest_items"])


def visit_shop(player):
    while True:
        print("\n========== VILLAGE SHOP ==========")
        print("1. Buy Weapons")
        print("2. Buy Armor")
        print("3. Buy Potions")
        print("4. Sell Items")
        print("0. Leave Shop")

        choice = ask_int("Choose: ", 0, 4)

        if choice == 0:
            return

        if choice in (1, 2):
            items = WEAPONS if choice == 1 else ARMORS

            inventory_key = (
                "weapons" if choice == 1 else "armors"
            )

            owned = player["inventory"][inventory_key]

            print("\nAvailable:")

            for i, item in enumerate(items, 1):
                print(
                    f"{i}. {item['name']} "
                    f"[{item['rank']}] - {item['price']} gold, "
                    f"Level {item['level']}+"
                )

            print("0. Cancel")

            i = ask_int("Buy which item: ", 0, len(items))

            if not i:
                continue

            item = items[i - 1]

            if player["level"] < item["level"]:
                print("Your level is too low.")

            elif item["name"] in owned:
                print("You already own this item.")

            elif player["gold"] < item["price"]:
                print("Not enough gold.")

            else:
                player["gold"] -= item["price"]
                owned.append(item["name"])

                if item["rank"] in (
                    "Rare",
                    "Super Rare",
                    "Epic",
                    "Mythical",
                    "Legendary"
                ):
                    player["collected_rare_items"].append(
                        item["name"]
                    )

                print("Purchased", item["name"])

        elif choice == 3:
            names = list(POTIONS)

            for i, name in enumerate(names, 1):
                print(
                    f"{i}. {name} - "
                    f"{POTIONS[name]['price']} gold"
                )

            print("0. Cancel")

            i = ask_int("Buy which potion: ", 0, len(names))

            if i:
                name = names[i - 1]
                price = POTIONS[name]["price"]

                if player["gold"] >= price:
                    player["gold"] -= price
                    player["potions"][name] += 1
                    print("Purchased", name)
                else:
                    print("Not enough gold.")

        elif choice == 4:
            inventory_menu(player)


def roll_loot(player, enemy):
    print("\nChecking loot...")

    roll = random.random() * 100
    cumulative = 0
    selected = None

    for rarity, data in RARITIES.items():
        cumulative += data["chance"]

        if roll <= cumulative:
            selected = rarity
            break

    if selected:
        choices = [
            w for w in WEAPONS
            if w["rank"] == selected
            and w["name"] not in player["inventory"]["weapons"]
        ]

        choices += [
            a for a in ARMORS
            if a["rank"] == selected
            and a["name"] not in player["inventory"]["armors"]
        ]

        if choices:
            item = random.choice(choices)

            if "damage" in item:
                player["inventory"]["weapons"].append(item["name"])
            else:
                player["inventory"]["armors"].append(item["name"])

            player["collected_rare_items"].append(item["name"])

            print(f"LOOT DROP: {selected} {item['name']}!")
            return

    if random.random() < 0.5:
        amount = random.randint(5, 25) * (
            1 + player["level"] // 10
        )

        player["gold"] += amount
        print("You found", amount, "bonus gold.")

    elif random.random() < 0.5:
        potion = random.choice(list(POTIONS))
        player["potions"][potion] += 1
        print("You found", potion + "!")


def battle(player, boss_name=None):
    if boss_name:
        enemy_name = boss_name
        base_hp = 250 + player["level"] * 35
        base_attack = 20 + player["level"] * 2

        enemy = {
            "hp": base_hp,
            "max_hp": base_hp,
            "attack": base_attack,
            "defense": player["level"] // 2,
            "gold": 250 + player["level"] * 10,
            "boss": True
        }

        print("\n========== BOSS BATTLE ==========")
        print("A mighty", enemy_name, "blocks your path!")

    else:
        eligible_count = min(
            len(ENEMY_NAMES),
            5 + max(0, player["level"] - 1) // 3 * 3
        )

        enemy_name = random.choice(ENEMY_NAMES[:eligible_count])
        scale = 1 + player["level"] * 0.12
        hp_base = random.randint(35, 65)

        enemy = {
            "hp": int(hp_base * scale),
            "attack": max(
                5,
                int(random.randint(7, 13) * scale)
            ),
            "defense": max(0, player["level"] // 8),
            "gold": random.randint(10, 30) * max(
                1,
                player["level"] // 5 + 1
            ),
            "boss": False
        }

        enemy["max_hp"] = enemy["hp"]
        print("\nA wild", enemy_name, "appeared!")

    defending = False
    turn = 0

    while enemy["hp"] > 0 and player["hp"] > 0:
        turn += 1

        print("\n================ YOUR TURN ================")
        print(
            f"{player['name']} HP "
            f"{player['hp']}/{player['max_hp']} | "
            f"Mana {player['mana']}/{player['max_mana']}"
        )

        print(
            f"{enemy_name} HP "
            f"{max(0, enemy['hp'])}/{enemy['max_hp']}"
        )

        print(
            "1. Attack\n"
            "2. Skills\n"
            "3. Heal\n"
            "4. Use Potion\n"
            "5. Defend\n"
            "6. Inventory\n"
            "7. View Stats\n"
            "8. Run"
        )

        action = ask_int("Choose action: ", 1, 8)

        if action == 1:
            damage = max(
                1,
                total_attack(player)
                - enemy["defense"]
                + random.randint(-3, 5)
            )

            if random.randint(1, 100) <= total_crit(player):
                damage = int(damage * player["crit_damage"])
                print("CRITICAL HIT!")

            enemy["hp"] -= damage
            print("You dealt", damage, "damage.")

        elif action == 2:
            skills = SKILLS[player["class"]]
            unlocked = min(4, 1 + (player["level"] - 1) // 5)

            for i, skill in enumerate(skills[:unlocked], 1):
                print(
                    f"{i}. {skill['name']} "
                    f"(Mana {skill['cost']})"
                )

            print("0. Cancel")
            s = ask_int("Choose skill: ", 0, unlocked)

            if s:
                skill = skills[s - 1]

                if player["mana"] < skill["cost"]:
                    print("Not enough mana.")

                else:
                    player["mana"] -= skill["cost"]

                    damage = max(
                        1,
                        int(total_attack(player) * skill["power"])
                        - enemy["defense"]
                    )

                    if (
                        skill["name"] == "Instant Kill"
                        and random.randint(1, 100) <= 5
                    ):
                        damage = enemy["hp"]
                        print("INSTANT KILL!")

                    enemy["hp"] -= damage
                    print(skill["name"], "dealt", damage, "damage.")

        elif action == 3:
            heal = 50 + player["level"] * 2
            before = player["hp"]

            player["hp"] = min(
                player["max_hp"],
                player["hp"] + heal
            )

            print("Heal restored", player["hp"] - before, "HP.")

        elif action == 4:
            use_potion(player, True)

        elif action == 5:
            defending = True
            print("Defend activated. Next incoming damage is reduced by 50%.")

        elif action == 6:
            inventory_menu(player)

        elif action == 7:
            show_stats(player)

        elif action == 8:
            if boss_name:
                print("You cannot flee from a boss battle!")

            elif random.randint(1, 100) <= 50:
                print("You escaped safely!")
                return

            else:
                print("Escape failed!")

        if enemy["hp"] <= 0:
            break

        if player["hp"] <= 0:
            break

        # Enemy special attack every third turn; bosses can also heal.
        enemy_damage = random.randint(
            max(1, enemy["attack"] - 4),
            enemy["attack"]
        )

        if enemy["boss"] and turn % 3 == 0:
            enemy_damage = int(enemy_damage * 1.6)
            print(enemy_name, "uses a powerful special attack!")

        if enemy["boss"] and turn % 4 == 0:
            enemy["hp"] = min(
                enemy["max_hp"],
                enemy["hp"] + int(enemy["max_hp"] * 0.08)
            )
            print(enemy_name, "uses a healing ability!")

        damage = max(0, enemy_damage - total_defense(player))

        if defending:
            damage = int(damage * 0.5)
            defending = False

        if random.randint(1, 100) <= 5:
            damage = int(damage * 1.5)
            print(enemy_name, "lands a critical hit!")

        player["hp"] -= damage

        print(
            enemy_name,
            "attacks for",
            damage,
            "damage. Your HP:",
            max(0, player["hp"])
        )

    if player["hp"] <= 0:
        player["hp"] = 0
        print("\n========== GAME OVER ==========")
        return

    print("\nYou defeated", enemy_name + "!")

    player["gold"] += enemy["gold"]
    player["exp"] += 100 if enemy["boss"] else 25

    player["enemies_defeated"] += (
        0 if enemy["boss"] else 1
    )

    if enemy["boss"]:
        player["bosses_defeated"] += 1

        boss_level = player["level"]
        player["defeated_boss_levels"].append(boss_level)

        player["unlocked_region"] = min(
            9,
            player["unlocked_region"] + 1
        )

        reward = random.choice([
            w for w in WEAPONS
            if w["rank"] in (
                "Rare",
                "Super Rare",
                "Epic",
                "Mythical",
                "Legendary"
            )
        ])

        if reward["name"] not in player["inventory"]["weapons"]:
            player["inventory"]["weapons"].append(reward["name"])

        player["collected_rare_items"].append(reward["name"])

        print("BOSS REWARD:", reward["name"])

        if player["level"] < MAX_LEVEL:
            player["level"] = min(
                MAX_LEVEL,
                ((player["level"] // 10) + 1) * 10
            )

    else:
        roll_loot(player, enemy)

    print("Gold earned:", enemy["gold"])

    level_up(player)

    player["buff_attack"] = 0
    player["buff_defense"] = 0
    player["buff_crit"] = 0


def current_boss_level(player):
    next_level = ((player["level"] // 10) + 1) * 10

    if player["level"] in BOSSES:
        next_level = player["level"]

    return next_level if next_level in BOSSES else None


def explore(player):
    region = REGIONS[player["unlocked_region"]]

    print(f"\nYou are exploring: {region}")

    boss_level = current_boss_level(player)

    if boss_level and player["level"] >= boss_level:
        print("The region boss is waiting!")

        if input("Challenge boss now? (y/n): ").strip().lower() == "y":
            battle(player, BOSSES[boss_level])

        return

    battle(player)


def save_game(player):
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(player, file, indent=4)

        print("Game saved successfully to", SAVE_FILE)

    except (OSError, TypeError) as error:
        print("Could not save game:", error)


def load_game():
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            player = json.load(file)

        required = (
            "name", "class", "level", "exp", "hp", "max_hp",
            "mana", "max_mana", "attack", "defense",
            "crit_chance", "gold", "weapon", "armor",
            "potions", "inventory", "enemies_defeated",
            "bosses_defeated", "unlocked_region"
        )

        if not all(key in player for key in required):
            raise ValueError("Save file is incomplete.")

        if (
            player["class"] not in CLASSES
            or not 1 <= int(player["level"]) <= MAX_LEVEL
        ):
            raise ValueError("Invalid player data.")

        for potion in POTIONS:
            player["potions"].setdefault(potion, 0)

        return player

    except FileNotFoundError:
        print("No saved game found.")

    except (OSError, ValueError, json.JSONDecodeError, TypeError) as error:
        print("Save file could not be loaded:", error)

    return None


def show_map(player):
    print("\n========== WORLD MAP ==========")

    for i, region in enumerate(REGIONS):
        status = (
            "UNLOCKED"
            if i <= player["unlocked_region"]
            else "LOCKED"
        )

        print(f"{i + 1}. {region} - {status}")

    print("Defeat each region boss every 10 levels to unlock the next region.")


def victory_screen(player):
    elapsed = int(player.get("play_time_seconds", 0))

    print("\n========== VICTORY: ELDORIA SAVED ==========")
    print("Player Name:", player["name"])
    print("Final Level:", player["level"])
    print("Total Gold:", player["gold"])
    print("Bosses Defeated:", player["bosses_defeated"])
    print("Enemies Defeated:", player["enemies_defeated"])

    print(
        "Weapons Collected:",
        len(player["inventory"]["weapons"])
    )

    print(
        "Rare Items Found:",
        len(set(player["collected_rare_items"]))
    )

    print(
        "Total Play Time:",
        f"{elapsed // 60} minutes {elapsed % 60} seconds"
    )

    score = (
        player["level"] * 100
        + player["gold"]
        + player["enemies_defeated"] * 25
        + player["bosses_defeated"] * 500
    )

    print("Final Score:", score)
    print("============================================")


def game_over_menu(player):
    while True:
        print("\n========== GAME OVER ==========")
        print("1. Retry (new character)")
        print("2. Load Save")
        print("3. Exit")

        choice = ask_int("Choose: ", 1, 3)

        if choice == 1:
            game_loop(make_player())
            return

        if choice == 2:
            loaded = load_game()

            if loaded:
                game_loop(loaded)

            return

        return


def game_loop(player):
    session_start = time.time()

    while player["hp"] > 0:

        if (
            player["level"] >= 100
            and player["bosses_defeated"] >= 10
        ):
            victory_screen(player)
            return

        print("\n========== FORGOTTEN REALM ==========")
        print("1. Explore and Battle")
        print("2. Visit Shop")
        print("3. Inventory")
        print("4. View Stats")
        print("5. World Map")
        print("6. Save Game")
        print("7. Main Menu")

        choice = ask_int("Choose: ", 1, 7)

        if choice == 1:
            explore(player)

        elif choice == 2:
            visit_shop(player)

        elif choice == 3:
            inventory_menu(player)

        elif choice == 4:
            show_stats(player)

        elif choice == 5:
            show_map(player)

        elif choice == 6:
            player["play_time_seconds"] += int(
                time.time() - session_start
            )

            save_game(player)
            session_start = time.time()

        elif choice == 7:
            player["play_time_seconds"] += int(
                time.time() - session_start
            )
            return

    player["play_time_seconds"] += int(
        time.time() - session_start
    )

    game_over_menu(player)


def instructions():
    print("""
THE KINGDOM OF ELDORIA HAS FALLEN INTO DARKNESS.

Create a hero, explore ten regions, defeat monsters and bosses,
collect weapons and armor, use potions, earn EXP and gold,
and defeat the Ancient Demon King at level 100.

Every 10 levels a boss guards the next region.
Save your progress from the game menu.
""")


def main():
    while True:
        print("\n======================================")
        print("       LEGENDS OF THE FORGOTTEN REALM")
        print("======================================")
        print("1. New Game")
        print("2. Continue")
        print("3. Instructions")
        print("4. Exit")

        choice = ask_int("Select: ", 1, 4)

        if choice == 1:
            game_loop(make_player())

        elif choice == 2:
            player = load_game()

            if player:
                game_loop(player)

        elif choice == 3:
            instructions()

        elif choice == 4:
            print("Thank you for playing, hero!")
            break


if __name__ == "__main__":
    main()