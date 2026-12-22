# Campus Explorer: Prog3 Final Project #

## Pair Members
| Name | Role |
| :--- | :--- |
| Cyrus Jared Mirabel | Partner A |
| Zeyhtird D. Gomez | Partner B |

**Section:** BSIT 2-2 | **Pair No.:** 8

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
Windows (PowerShell):
```
.\.venv\Scripts\Activate.ps1
```

Windows (Command Prompt):
```
.venv\Scripts\activate.bat
```

macOS/Linux:
```
source .venv/bin/activate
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

## Troubleshooting
| Problem | What to try |
| :--- | :--- |
| `python` is not recognized | On Windows, try `py --version`. If Python is missing, install Python 3.11+ from python.org and reopen the terminal. |
| `No module named requests` or `pytest` | Activate `.venv`, then run `python -m pip install -r requirements.txt`. Make sure your editor uses the interpreter inside `.venv`. |
| PowerShell blocks activation | Use Command Prompt with `.venv\Scripts\activate.bat` instead of changing security settings. |
| "Network or request error occurred" | Check your internet connection and try again. The error is also logged in `output/error.txt`. |
| "File not found" or "Access denied" when saving | Run `python main.py` from the project folder and make sure `output/` is writable. |
| `pytest` collects 0 tests | Run `python -m pytest -v` from the project root, where the `tests` folder is. |