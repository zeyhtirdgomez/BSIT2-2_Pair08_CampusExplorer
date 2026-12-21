from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json

from requests.exceptions import HTTPError, RequestException

def main():
    while True:
        print('===== Campus Explorer =====')
        print("Add something to search or keep it blank")
        name = input("Search for name: ")
        city = input("Search for city: ")

        try:
            raw_data = fetch_users()
            normalized_users = normalize_users(raw_data)
            filtered_users = filter_users(normalized_users, name, city)

            print("\n===== Search Results =====")
            if filtered_users.get("count") == 0:
                print("No matches found")

            else:
                print(f"Matches found: {filtered_users.get('count')}\n")
                for user in filtered_users.get('users'):
                    print(f"ID: {user.get('id')}")
                    print(f"Name: {user.get('name')}")
                    print(f"Email: {user.get('email')}")
                    print(f"City: {user.get('city')}")
                    print(f"Company: {user.get('company')}")
                    print("--------------------------")

                rate_limit = 3
                tries = 0
                for i in range(rate_limit):
                    choice = input("Save result [y/n]? ").lower()
                    match choice:
                        case 'y':
                            file_path = save_json(filtered_users, "./output")
                            print(f"File saved at {file_path}")
                            break
                        case 'n':
                            break
                        case _:
                            print("Invalid choice")
                            tries += 1

                if tries >= rate_limit:
                    print("Max amount of tries exceeded.")

            

        except FileNotFoundError as e:
            print(f"File not found. Please check the file path.")
        except PermissionError as e:
            print(f"Access denied for '{e.filename}'. Please check file permissions.")
        except HTTPError as e:
            print(f"HTTP error occurred (Status {e.response.status_code}): {e}")
        except RequestException as e:
            print(f"Network or request error occurred. Please check your internet connection or connection string and try again.")
        except TypeError as e:
            print(f"Unexpected data format received. Please try again later.")
        except Exception as e:
            print(f"Something went wrong. Please try again.")

        choice = input("Want to continue (press q to quit)? ").lower() # Fix Add Cyrus Jared Mirabel
        print()
        match choice:
            case 'q':
                break

if __name__ == "__main__":
    main()
