def normalize_users(raw_data):
    '''
    This function normalize users by extracting certain information, such as:
    id, name, email, city, and company 
    '''

    normalized_user = [] 
    for user in raw_data:
        normalized_user.append(
            {
                'id': user.get('id', 'Unknown') or 'Unknown',
                'name': user.get('name', 'Unknown') or 'Unknown',
                'email': user.get('email', 'Unknown') or 'Unknown',
                'city': ((user.get('address') or {}).get('city', 'Unknown')) or 'Unknown',
                'company': ((user.get('company') or {}).get('name', 'Unknown')) or 'Unknown'
            }
        )

    return normalized_user

def filter_users(users, search_text=None, city=None): # Parameters: users - normalized_data; search_text - search filter for name (based on project brief); city - city
    '''
    Filter users by name or city
    '''

    filtered_users = []
    if search_text is None and city is None:
        return {
            "users" : users,
            "count" : len(users)
        }

    search_text, city = (search_text or '').lower(), (city or '').lower()

    for user in users:
        user_name, user_city = user.get('name').lower(), user.get('city').lower()
        if search_text in user_name and city in user_city:
            filtered_users.append(user)
    
            
    return {
        "users" : filtered_users,
        "count" : len(filtered_users)
    }

if __name__ == '__main__':
    pass