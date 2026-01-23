def show_goals(goal_list):
    if not goal_list:
        print("The list is empty.")
    else:
        for n, goal in enumerate(goal_list, start=1):
            print(f"{n}. {goal}")

def delete_goal(goal_list, number):
    if number < 1 or number > len(goal_list):
        print("You entered an invalid number.")
    else:
        removed = goal_list.pop(number - 1)
        print(f"Removed goal: {removed}")
        save_goals(goal_list)

def save_goals(goal_list):
    #Save main file
    with open("goals.txt","w") as f:
        for goal in goal_list:
            f.write(goal + "\n")
    #Save backup file
    with open("goals_backup.txt", "w") as f:
        for goal in goal_list:
            f.write(goal + "\n")

    print("Saved goals (backup created).")

def load_goals():
    goals = []
    try:
        with open("goals.txt", "r") as f:
            for line in f:
                goals.append(line.strip())

        if goals:
            print(f"Loaded {len(goals)} goals from file.")
        else:
            print("Goals file is empty.")

    except FileNotFoundError:
        print("No saved goals found.")

    return goals

def clear_goals(goal_list):
    goal_list.clear()
    save_goals(goal_list)
    print("All goals have been cleared")

def edit_goal(goal_list, number, new_text):
    if number < 1 or number > len(goal_list):
        print("You entered an invalid number")
    else:
        old_goal = goal_list[number -1]
        goal_list[number - 1] = new_text
        save_goals(goal_list)
        print(f"Updated goal: '{old_goal}' → '{new_text}'")

def search_goals(goal_list, query):
    results=[]

    for goal in goal_list:
        if query.lower() in goal.lower():
            results.append(goal)

    if not results:
        print("No matching goals found")
    else:
        print("Search results")
        for n, goal in enumerate(results, start=1):
            print(f"{n}. {goal}")

def export_goals(goal_list, filename="export.txt"):
    with open(filename, "w") as f:
        for n, goal in enumerate(goal_list, start=1):
            f.write(f"{n}. {goal}\n")
    print(f"GOals exported to {filename}")
    





        


goals = load_goals()

while True:
    print("\n--- Menu ---")
    print("1. Add a goal")
    print("2. Show goals")
    print("3. Delete a goal")
    print("4. Clear all goals")
    print("5. Edit a goal")
    print("6. Search goals")
    print("7. Export goals")
    print("8. Exit")
    
    choice = input("Enter option 1-8: ")
    
    if choice == "1":
        goal = input("Enter your goal: ")
        goals.append(goal)
        save_goals(goals)
        print(f"Added goal: {goal}")
    
    elif choice == "2":
        print("Your goals:")
        show_goals(goals)
    
    elif choice == "3":
        if not goals:
            print("The goal list is empty, nothing to delete.")
            continue
        show_goals(goals)
        number = int(input("Enter the number of the goal you want to delete: "))
        delete_goal(goals, number)

    elif choice == "4":
        clear_goals(goals)

    elif choice == "5":
        if not goals:
            print("The goal list is empty, nothing to edit.")
            continue
        show_goals(goals)
        number = int(input("Enter the number of the goal to edit: "))
        new_text = input("Enter the new goal text: ")
        edit_goal(goals, number, new_text)

    elif choice == "6":
        if not goals:
            print("The goal list is empty, nothing to search.")
            continue
        query=input("Enter text to search:")
        search_goals(goals,query)

    elif choice == "7":
        if not goals:
            print("The goal list is empty, nothing to export")
            continue
        export_goals(goals)

    
    elif choice == "8":
        print("Exiting the program!")
        break
    
    else:
        print("Unknown option, please try again.")
