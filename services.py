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

if __name__ == '__main__':
    data = [{}]
    print(normalize_users(data))