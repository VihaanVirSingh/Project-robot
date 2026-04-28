# Jerry
Jerry = {
    "name": "Jerry",
    "model": "R2-D2",
    "manufacturer": "Industrial Automaton Inc. Ltd.",
    "function": "Astromech droid",
    "features": [
        "Holographic projector",
        "Electric shock prod",
        "Buzz saw",
        "Fire extinguisher"
    ],
    "personality": "Loyal, resourceful and brave"
}

# Tom
Tom = {
    "name": "Tom",
    "model": "C-3PO",
    "manufacturer": "Industrial Automaton Inc. Ltd.",
    "function": "Protocol droid",
    "features": [
        "Language translation",
        "Diplomatic skills",
        "Computational analysis"
    ],
    "personality": "Polite, helpful and curious"
}


def introduction(robot):
    print(
        f"Hello, I am {robot['name']}, a {robot['model']} model manufactured by {robot['manufacturer']}. "
        f"I am an {robot['function']} with features such as {', '.join(robot['features'])}. "
        f"I am known for being {robot['personality']}.")

name = input("name of robot you want introduction of:   ")
if name == "Jerry":
    introduction(Jerry)
elif name == "jerry":
    introduction(Jerry)
elif name == "Tom":
    introduction(Tom)
elif name == "tom":
    introduction(Tom)
else:
    print("Robot not found. Please choose Jerry or Tom.")
    #done
    

