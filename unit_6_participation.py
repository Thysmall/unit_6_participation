"""
Name: 6-8: Pets Participation
Author: Jordan Betz
Description: List of dictionaries about pets that get printed
Date: 2/18/2026
"""

# Creating dictionary of each pet
dog_1: dict[str, str] = {
    'name': 'Lola',
    'owner': 'Jordan Betz',
    'breed': 'Mutt'
}

dog_2: dict[str, str] = {
    'name': 'mara',
    'owner': 'Tabi Betz',
    'breed': 'Great Dane'
}

dog_3: dict[str, str] = {
    'name': 'arwin',
    'owner': 'Karon Betz',
    'breed': 'German Shepard'
}

dog_4: dict[str, str] = {
    'name': 'max',
    'owner': 'Matthew Puckett',
    'breed': 'Corgi'
}

# Create list of pets
pets: list[dict[str, str]] = [ dog_1, dog_2, dog_3, dog_4 ]

# For loop through each pet
for pet in pets:
    print(f"{pet.get('owner')} owns the dog {pet.get('name')},",
          f"which is a {pet.get('breed')}")
    