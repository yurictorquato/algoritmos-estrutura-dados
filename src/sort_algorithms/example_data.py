from src.sort_algorithms.basic_employee import BasicEmployee

planets = [
    "Earth-3",
    "Mars-4",
    "Jupiter-5",
    "Saturn-6",
    "Mercury-1",
    "Venus-2",
    "Uranus-7",
    "Neptune-8",
    "Pluto-9",
]

employee_details = [
    ("Jane", "Evans", 4586),
    ("Mary", "Amis", 4725),
    ("John", "Charles", 1330),
    ("Mike", "Blogs", 4586),
    ("Adele", "Freeman", 5729),
    ("John", "Doe", 8792),
    ("Kingsley", "Amis", 3729),
]

vehicles = [
    {"name": "dream", "model": "Honda 250T"},
    {"name": "roadster", "model": "BMW R1100"},
    {"name": "er5", "model": "Kawasaki ER5"},
    {"name": "can-am", "model": "Bombardier Can-Am 250"},
    {"name": "virago", "model": "Yamaha XV250"},
    {"name": "tenere", "model": "Yamaha XT650"},
    {"name": "jimny", "model": "Suzuki Jimny 1.5"},
    {"name": "fiesta", "model": "Ford Fiesta Ghia 1.4"},
]

employee_list = [BasicEmployee(*detail) for detail in employee_details]

vikings = [
    "Øyvind",
    "Åge",
    "Bjørnhild",
    "Håkon",
    "Børge",
    "Øydis",
    "Bjørn",
    "Jørn",
    "Åse",
    "Sølvi",
]
