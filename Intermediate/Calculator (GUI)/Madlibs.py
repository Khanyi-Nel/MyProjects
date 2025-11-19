# Mad Libs Project

# Step 1: Introduction
print("Welcome to the Mad Libs: Farm Adventure!")
print("You will need to input various types of words to complete the story.\n")

# Step 2: Read the story template
with open("story_template.txt", "r") as file:
    story_template = file.read()

# Step 3: Collect user inputs for placeholders
placeholders = ["adjective1", "place2", "adjective2", "verb1", "adjective3", 
                "adjective4", "adjective5", "place1", "noun1", "noun2", "noun3", "place3"]

user_inputs = {}
for placeholder in placeholders:
    user_input = input(f"Enter a {placeholder.replace('1','').replace('2','').replace('3','')}: ")
    # If the user enters nothing, we can use default words
    if not user_input:
        defaults = {
            "adjective1": "small",
            "place2": "Ladysmith",
            "adjective2": "creative",
            "verb1": "sing",
            "adjective3": "shy",
            "adjective4": "spacious",
            "adjective5": "green",
            "place1": "farm",
            "noun1": "fruits",
            "noun2": "vegetables",
            "noun3": "tape recorder",
            "place3": "basement"
        }
        user_input = defaults[placeholder]
    user_inputs[placeholder] = user_input

# Step 4: Replace placeholders in the story
story = story_template
for key, value in user_inputs.items():
    story = story.replace(f"[{key}]", value)

# Step 5: Display the new story
print("\nHere is your Mad Libs story:\n")
print(story)

