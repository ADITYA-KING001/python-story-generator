# Story Generator
# Beginner-friendly Python Mini Project


# Function to generate the story
def generate_story(name, age, place, animal, hobby):

    # List of possible story endings
    endings = [
        "In the end, they returned home with an unforgettable memory.",
        "Finally, they discovered that the adventure was only the beginning.",
        "After that amazing day, everyone remembered their adventure."
    ]

    print("\n----- YOUR STORY -----\n")

    print(f"Once upon a time, there was a {age}-year-old person named {name}.")
    print(f"{name} loved spending time at {place}.")
    print(f"One day, while {name} was busy {hobby},")
    print(f"a friendly {animal} suddenly appeared.")

    print(f"\n{name} was surprised but decided to follow the {animal}.")
    print(f"Together, they went on an exciting adventure around {place}.")

    # Select an ending using a simple condition
    if age >= 18:
        ending = endings[0]
    else:
        ending = endings[1]

    print(ending)

    print("\n----- THE END -----")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
place = input("Enter your favorite place: ")
animal = input("Enter your favorite animal: ")
hobby = input("Enter your hobby or favorite activity: ")


# Calling the function
generate_story(name, age, place, animal, hobby)
