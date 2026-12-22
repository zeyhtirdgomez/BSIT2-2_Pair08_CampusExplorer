# Campus Explorer: Prog3 Final Project #

## Project Description
Campus Explorer is a simple Python CLI application that retrieves fictional user data from JSONPlaceholder API, search and filter the data based on name and city, and saves a report to a JSON file.

## Features
1. Retrieve user records from JSONPlaceholder API.
2. Normalize API data into simplified structure.
3. Filter users by name.
4. Filter users by city.
5. Perform case-insensitive searches.
6. Display matching records and their count.
7. Export filtered result as a JSON file.
8. Handle HTTP Errors and network connection failures.
9. Run automated test using pytest.
10. Logs error messages for detection in output directory.
## Requirements
| Requirements | Purpose
| :--- | :--- |
| Python 3.11 | Support the functions and environment used in development. |
| pip (Python package installer) | Install dependencies required. |
| Internet connection | To retrieve data from JSONPlaceholder, though the application would not crash without internet. |

## Installation and Setup
### 1. Download the file
**Option 1 (Unzip package):**
1. Download ZIP file
2. Extract the ZIP file
3. Open the extracted campus_explorer folder to your IDE

**Option 2 (Clone Repository):**
```
git clone https://github.com/zeyhtirdgomez/BSIT2-2_Pair08_CampusExplorer
cd BSIT2-2_Pair08_CampusExplorer
```

### 2. Setup the virtual environment
Create a virtual environment
```
python -m venv .venv
```

Activate virtual environment
```
.\.venv\Scripts\activate.ps1
```

Install dependencies
```
python -m pip install -r requirements.txt
```

## Running the Application
Make sure the virtual environment is activated. Then run:
```
python main.py
```

Follow the prompts and instructions in the CLI to search and save the data.

## Running Tests
Make sure the virtual environment is activated. Then run:
```
python -m pytest -v
```

This command runs automated tests and display the results on CLI

The test covers:
- API requests and error handling
- User data normalization
- Name and city filtering
- JSON report exporting

### Example Usage 
```
===== Campus Explorer =====
Add something to search or keep it blank
Search for name: in
Search for city: 

===== Search Results =====
Matches found: 3

ID: 2
Name: Ervin Howell
Email: Shanna@melissa.tv
City: Wisokyburgh
Company: Deckow-Crist
--------------------------
ID: 3
Name: Clementine Bauch
Email: Nathan@yesenia.net
City: McKenziehaven
Company: Romaguera-Jacobson
--------------------------
ID: 10
Name: Clementina DuBuque
Email: Rey.Padberg@karina.biz
City: Lebsackbury
Company: Hoeger LLC
--------------------------
Save result [y/n]? y
Saved successfully.
File saved at output\results.json
Want to continue (press q to quit)? q
```



### Folder Structure
```
campus_explorer
|   .gitignore
|   api_client.py
|   main.py
|   README.md
|   requirements.txt
|   services.py
|   storage.py
|
+---evidence
+---output
|       error.txt
|       results.json
|
+---tests
    |   test_api_client.py
    |   test_services.py
    |   test_storage.py
    |
    +---fixtures
           users.json
```