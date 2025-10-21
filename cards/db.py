TAGS = [
    {
        "id": 1,
        "name": "Spell",
        "color": "red",
        "hex": "#FF0000",
    },
    {
        "id": 2,
        "name": "Creature",
        "color": "green",
        "hex": "#00FF00",
    },
    {
        "id": 3,
        "name": "Artifact",
        "color": "gray",
        "hex": "#808080",
    },
    {
        "id": 4,
        "name": "Enchantment",
        "color": "blue",
        "hex": "#0000FF",
    }
]

CATEGORIES = [
    {
        "id": 1,
        "name": "Common",
    },
    {
        "id": 2,
        "name": "Uncommon",
    },
    {
        "id": 3,
        "name": "Rare",
    },
    {
        "id": 4,
        "name": "Legendary",
    }
]

CARDS = [
    {
        "id": 1,
        "name": "Fireball",
        "description": "Deals damage to target creature or player.",
        "tag_ids": [1],
        "category_id": 1,
        "is_public": True,
        "created_at": "2024-01-15T10:00:00Z",
    },
    {
        "id": 2,
        "name": "Goblin Warrior",
        "description": "A fierce goblin ready for battle.",
        "tag_ids": [2, 3],
        "category_id": 1,
        "is_public": True,
        "created_at": "2024-02-20T12:30:00Z",
    },
    {
        "id": 3,
        "name": "Mystic Amulet",
        "description": "An artifact that grants magical protection.",
        "tag_ids": [3, 4],
        "category_id": 3,
        "is_public": False,
        "created_at": "2024-03-05T09:15:00Z",
    },
    {
        "id": 4,
        "name": "Enchanted Forest",
        "description": "A place where magic thrives.",
        "tag_ids": [4],
        "category_id": 4,
        "is_public": True,
        "created_at": "2024-04-10T14:45:00Z",
    },
]