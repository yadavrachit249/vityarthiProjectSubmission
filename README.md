# **CLI Calorie Tracker Application**

A Python-based Command Line Interface (CLI) application designed for tracking daily caloric and macronutrient intake. This utility facilitates the management of a custom food database, utilizes fuzzy string matching for item retrieval, and calculates nutritional values based on user-defined portion sizes.

## **Features**

* **Food Database Management:** Facilitates the viewing and addition of food items with specific nutritional values (Calories, Protein, Carbohydrates, Fat) per 100g unit.  
* **Fuzzy Search Algorithm:** Utilizes the difflib library to implement approximate string matching, enabling the retrieval of food items despite minor typographic errors.  
* **Daily Tracking System:** Calculates specific macronutrient data based on selected food items and input quantities (in grams).  
* **History Management:**  
  * Maintains a log of all tracked food items.  
  * Provides real-time calculation of total calories consumed.  
  * Allows for the removal of specific entries from the tracking history.  
* **Data Persistence:**  
  * The food database is serialized to food.csv.  
  * User history is serialized to tracked\_food.json.  
  * Necessary files are automatically generated upon initialization if they do not exist.

## **Prerequisites**

This application requires **Python 3.x**. The project relies on the pandas library for data manipulation.

### **Dependencies**

* pandas (Data manipulation and analysis)  
* difflib (Standard library; utilized for text matching)  
* os (Standard library; utilized for file system operations)

## **Installation and Usage**

1. Repository Setup:  
   Clone or download the repository to the local machine.  
2. Dependency Installation:  
   Install the required pandas library using pip:  
   pip install pandas

3. Execution:  
   Run the application via the command line:  
   python calorie\_tracker.py

   *(Note: Ensure the Python script is named calorie\_tracker.py or adjust the command to match the filename.)*

## **Data Structure**

The application manages data persistence using two local files. These are automatically generated during the initial execution.

### **1\. food.csv**

Contains the base nutritional information database.

| Column | Description |
| :---- | :---- |
| **Food Item** | Name of the food entity |
| **Calories (per 100g)** | Energy value |
| **Protein (g)** | Protein content |
| **Carbs (g)** | Carbohydrate content |
| **Fat (g)** | Fat content |

### **2\. tracked\_food.json**

Stores the user's consumption history. This file is updated whenever the "Track Food" function is executed.

## **Application Menu Options**

Upon execution, the application presents the following interface options:

1. **View all food items:** Displays the complete contents of food.csv.  
2. **Add a new food item:** Allows input of nutritional statistics per 100g.  
3. **Search food item by name:** Locates items to view statistics without adding them to the daily log.  
4. **Track Food:** Initiates the search, confirmation, and quantity input process for consumption tracking.  
5. **View Tracked Food Items:** Displays the consumption history and total caloric sum.  
6. **Delete Tracked Food Item:** Removes specific entries from the history log by index.  
7. **Exit:** Terminates the application.