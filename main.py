import pandas as pd
import difflib
import os

# Load food data
if os.path.exists('food.csv'):
    data = pd.read_csv('food.csv')
else:
    print("food.csv not found. Starting with an empty database.")
    data = pd.DataFrame(columns=['Food Item', 'Calories (per 100g)', 'Protein (g)', 'Carbs (g)', 'Fat (g)'])

menu = """Welcome to Calorie Tracker App!
Track calories and remain healthy.
Choose menu:
1) View all food items
2) Add a new food item
3) Search food item by name
4) Track Food
5) View Tracked Food Items
6) Delete Tracked Food Item
7) Exit
"""

def view_food_items():
    print(data)
    print("-" * 5, '\n\n')

def add_food_item():
    
    global data 
    
    name = input("Enter food name: ")
    
    # Now we can safely check data for duplicates because it's declared global
    if not data.empty and name.lower() in data['Food Item'].astype(str).str.lower().values:
        print("Item already exists (names are not case sensitive).")
        print("-" * 5, '\n\n')
        return

    try:
        calories = int(input("Enter calories: "))
        protein = int(input("Enter protein (g): "))
        carbs = int(input("Enter carbs (g): "))
        fat = int(input("Enter fat (g): "))
    except ValueError:
        print("Invalid input. Please enter numbers for nutritional values.")
        return

    new_item = pd.DataFrame({
        'Food Item': [name], 
        'Calories (per 100g)': [calories], 
        'Protein (g)': [protein], 
        'Carbs (g)': [carbs], 
        'Fat (g)': [fat]
    })
    
    data = pd.concat([data, new_item], ignore_index=True)
    data.to_csv('food.csv', index=False)
    print("Food item added successfully.")
    print("-" * 5, '\n\n')

def search_food_item():
    print("-" * 3, "Search results", "-" * 3)
    name = input("Enter food name to search: ").lower()
    
    if not data.empty:
        # Create mapping dictionary: {lowercase_name: Original_Name}
        food_map = {x.lower(): x for x in data['Food Item'].astype(str)}
        
        # Search using lowercase keys
        matches = difflib.get_close_matches(name, list(food_map.keys()), n=5, cutoff=0.5)
        
        if matches:
            for match in matches:
                # Retrieve the original name using the map
                original_name = food_map[match]
                item = data[data['Food Item'] == original_name].iloc[0]
                print(f"{item['Food Item']}: {item['Calories (per 100g)']} cal, {item['Protein (g)']}g pro, {item['Carbs (g)']}g carbs, {item['Fat (g)']}g fat")
        else:
            print("No matching food items found.")
    else:
        print("Database is empty.")
    print("-" * 5, '\n\n')

def track_food():
    while True:
        name = input("Enter food name to track (or 'q' to go back): ").lower()
        if name == 'q':
            return
        
        if data.empty:
            print("No food items in database.")
            return

        
        food_map = {x.lower(): x for x in data['Food Item'].astype(str)}

        matches = difflib.get_close_matches(name, list(food_map.keys()), n=5, cutoff=0.5)
        
        if matches:
            print("\nDid you mean:")
            for i, match in enumerate(matches):
                print(f"{i + 1}) {food_map[match]}")
            print("0) Search again")

            try:
                choice = int(input("Select item number: "))
                if choice == 0:
                    continue
                
                if 1 <= choice <= len(matches):
                    selected_lower = matches[choice - 1]
                    selected_food = food_map[selected_lower]
                    tracked_item = data[data['Food Item'] == selected_food].iloc[0]

                    print(f"\n--- Nutritional Info for '{selected_food}' (per 100g) ---")
                    print(f"Calories : {tracked_item['Calories (per 100g)']} kcal")
                    print(f"Protein  : {tracked_item['Protein (g)']} g")
                    print(f"Carbs    : {tracked_item['Carbs (g)']} g")
                    print(f"Fat      : {tracked_item['Fat (g)']} g")
                    print("-" * 40)

                    confirm = input("Is this the correct item? (y/n): ").lower()
                    if confirm != 'y':
                        print("Cancelled. Let's search again.\n")
                        continue 

                    try:
                        quantity = int(input("Enter quantity consumed (g): "))
                    except ValueError:
                        print("Please enter a valid number for quantity.")
                        continue

                    print(f"Tracked {quantity}g of {selected_food}.")
                    
                    tracked_data = {
                        'Food Item': tracked_item['Food Item'],
                        'Calories': tracked_item['Calories (per 100g)'] * quantity / 100,
                        'Protein': tracked_item['Protein (g)'] * quantity / 100,
                        'Carbs': tracked_item['Carbs (g)'] * quantity / 100,
                        'Fat': tracked_item['Fat (g)'] * quantity / 100
                    }
                    
                    new_tracked_df = pd.DataFrame([tracked_data])
                    
                    if os.path.exists('tracked_food.json'):
                        try:
                            existing_tracked_df = pd.read_json('tracked_food.json', lines=True)
                            final_df = pd.concat([existing_tracked_df, new_tracked_df], ignore_index=True)
                        except ValueError:
                            final_df = new_tracked_df
                    else:
                        final_df = new_tracked_df
                        
                    final_df.to_json('tracked_food.json', orient='records', lines=True)
                    print("Tracked successfully!")
                    return 
                else:
                    print("Invalid choice. Try again.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        else:
            print("No matching food items found.")
        print("-" * 5, '\n\n')

def view_tracked_food():
    if os.path.exists('tracked_food.json'):
        try:
            tracked_data = pd.read_json('tracked_food.json', lines=True)
            if not tracked_data.empty:
                print(tracked_data)
                print(f"\nTotal Calories Consumed: {tracked_data['Calories'].sum():.2f}")
            else:
                print("Tracked history is empty.")
        except ValueError:
            print("Error reading tracked food file.")
    else:
        print("No tracked food data found.")
    print("-" * 5, '\n\n')

def delete_tracked_food():
    if os.path.exists('tracked_food.json'):
        try:
            tracked_data = pd.read_json('tracked_food.json', lines=True)
            if tracked_data.empty:
                print("Tracked history is empty. Nothing to delete.")
                return

            print("\n--- Current Tracked Items ---")
            print(tracked_data)
            print("-" * 20)
            print("Refer to the leftmost column (index) for the Item ID.")
            
            try:
                idx = int(input("Enter the index number of the item to delete: "))
                if idx in tracked_data.index:
                    confirm = input(f"Are you sure you want to delete item at index {idx}? (y/n): ").lower()
                    if confirm == 'y':
                        tracked_data = tracked_data.drop(idx)
                        tracked_data = tracked_data.reset_index(drop=True)
                        tracked_data.to_json('tracked_food.json', orient='records', lines=True)
                        print("Item deleted successfully.")
                    else:
                        print("Deletion cancelled.")
                else:
                    print("Index not found. Please enter a valid index from the table above.")
            except ValueError:
                print("Invalid input. Please enter a numeric index.")
        except ValueError:
            print("Error reading tracked data.")
    else:
        print("No tracked food data found.")
    print("-" * 5, '\n\n')

def main():
    while True:
        print(menu)
        choice = input("Enter your choice (1-7): ")
        if choice == '1':
            view_food_items()
        elif choice == '2':
            add_food_item()
        elif choice == '3':
            search_food_item()
        elif choice == '4':
            track_food()
        elif choice == '5':
            view_tracked_food()
        elif choice == '6':
            delete_tracked_food()
        elif choice == '7':
            print("Exiting the app. Stay healthy!")
            break
        else:
            print("Invalid choice. Please try again.")

main()