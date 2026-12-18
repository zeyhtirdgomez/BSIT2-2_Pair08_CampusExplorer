def normalize_users(raw_data):
    '''
    This function normalize users by extracting certain information, such as:
    id, name, email, city, and company 
    '''

    normalized_user = [] 
    for user in raw_data:
        normalized_user.append(
            {
                'id': user.get('id', 'Unknown'),
                'name': user.get('name', 'Unknown'),
                'email': user.get('email', 'Unknown'),
                'city': (user.get('address') or {}).get('city', 'Unknown'),
                'company': (user.get('company') or {}).get('name', 'Unknown')
            }
        )

    return normalized_user

def filter_users(users=None, search_text=None, city=None): # Parameters: users - normalized_data; search_text - search filter for name (based on project brief); city - city
    '''
    Filter users by name or city
    '''

    filtered_users = []
    if search_text is None and city is None:
        return users

    search_text, city = search_text.lower(), city.lower()

    for user in users:
        if search_text in user.get('name').lower():
            filtered_users.append(user)
        elif city in user.get('city').lower():
            filtered_users.append(user)

    return filtered_users

if __name__ == '__main__':
    pass