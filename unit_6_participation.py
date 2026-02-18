"""
Name: 6-8: Pets Participation
Author: Jordan Betz
Description: List of dictionaries about pets that get printed
Date: 2/18/2026
"""

# Create list of pets
pets: list[dict[str, str]] = []

# Function to create a dog and push it into the list
def create_dog(name: str, owner: str, breed:str):
    dog: dict[str, str] = {
        'name': name,
        'owner': owner,
        'breed': breed
    }
    pets.append(dog)

# Creating dictionary of each pet
create_dog('Lola', 'Jordan Betz', 'Mutt')
create_dog('Mara', 'Tabi Betz', 'Great Dane')
create_dog('Arywin', 'Karon Betz', 'German Shepherd')
create_dog('Max', 'Matthew Puckett', 'Corgi')

# For loop through each pet
print("Here are the dogs! \n")
for pet in pets:
    print(f"{pet.get('owner')} owns the dog {pet.get('name')},",
          f"which is a {pet.get('breed')}.")
    