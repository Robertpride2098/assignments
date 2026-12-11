
# user profile
# robert pride
# difficulty 1/10 easy as pie 





def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""

    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info
user_profile = build_profile('Robert', 'Pride',
                             location='Philadelphia',
                             field='Gaming ')
print(user_profile)