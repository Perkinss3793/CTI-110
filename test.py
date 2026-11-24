# Create a game where the main character is represented by a dictionary

import random
import time


def battle_rabbit(hero):
    
    print(f"{hero["name"]} has encountered an evil rabbit 🐰")
    print()
    gets_away = random.choice([0,1])
    if gets_away == 0:
        print(f"{hero["name"]} got away! YAY")
    else:
        damage = random.randint(5,15)
        print(f"You took {damage} points of damage!")
        hero["health"] = hero["health"] - damage
    show_stats(hero)


def create_hero():
    hero_name = input("What will you name your hero? ")
    hero = {"name": hero_name, "health":50, "inventory":["🍄", "🗡️"]}
    return hero

def show_stats(hero):
    print("--------------------------------------------------------------")
    for k, v in hero.items():
        print(f"{k}:{v}")
    print("--------------------------------------------------------------")
def main():
    print()
    print("Welcome to the Fighting Forest 👍💕")
    
    # Call the function that returns the hero as a
    hero = create_hero()
    show_stats(hero)
    
    print("You are wandering along all innocent ....")
    time.sleep(3)
    # Battle the rabbit
    battle_rabbit(hero)
if __name__  == "__main__":
    main()
