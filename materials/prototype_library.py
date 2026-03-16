import random


PROTOTYPES = [

    "BCC",
    "FCC",
    "HCP",

    "L10",
    "B2",
    "DO22",

    "1:5",
    "2:14:1",

    "Boride",
    "Carbide"
]


def get_random_prototype():

    return random.choice(PROTOTYPES)