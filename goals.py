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
        removed = goal_list.pop(number-1)
        print(f"Removed goal: {removed}")

goals = []

while True:
    print("\n--- Menu ---")
    print("1. Add a goal")
    print("2. Show goals")
    print("3. Delete a goal")
    print("4. Exit")
    
    choice = input("Enter option 1-4: ")
    
    if choice == "1":
        goal = input("Enter your goal: ")
        goals.append(goal)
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
        print("Exiting the program!")
        break
    
    else:
        print("Unknown option, please try again.")
