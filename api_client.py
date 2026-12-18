import datetime as dt
import requests
from requests.exceptions import HTTPError, RequestException

def fetch_users():
    ''' 
    - Fetch users from jsonplaceholder.typicode.com/users
    - Returns JSON response or error
    '''

    try:
        # Sends request
        response = requests.get('https://jsonplaceholder.typicode.com/users', timeout=10)

        # Raises an error if status is 4xx or 5xx
        response.raise_for_status()

        # Parse response to json
        data = response.json()

        if not isinstance(data, list):
            raise TypeError("Expected a list of users from the API.")
        
        return data
    
    except HTTPError as http_error:
        # Catches HTTP error and log in error.txt
        error = create_error_response('HTTP error occured.', http_error)
        error_logger(error)

        raise

    except RequestException as request_exception:
        # This catches connection failures or errors, prints in console and log in error.txt
        error = create_error_response('Request exception occured.', request_exception)
        error_logger(error)
       
        raise

    except TypeError as type_error:
        # This catches type or object mismatch or when response does not return a list
        error = create_error_response('Type error occured.', type_error)
        error_logger(error)

        raise   


def create_error_response(description, details):
    timestamp = dt.datetime.now()
    return {
        "description": description,
        "timestamp": timestamp,
        "details": details
    }


def error_logger(error):
    with open('./output/error.txt', 'a', encoding='utf-8') as file:
        file.write(f"{error.get('description')} : {error.get('timestamp')} \n")


if __name__ == "__main__":
    print(fetch_users())