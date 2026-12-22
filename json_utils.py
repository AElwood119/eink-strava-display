def validate_json_dict(data, required_keys):
    if not data:
        print("Data file is empty.")
        return None
    elif not isinstance(data, dict):
        print("Data is not a dictionary.")
        return None
    elif not all(key in data for key in required_keys):
        print("Data is missing a required information.")
        return None
    else:
        return data
    
def validate_json_list(data, required_keys):
    if not isinstance(data, list):
        print("Data is not a list.")
        return None

    # Checks that each item in the list contains required keys
    for index, item in enumerate(data):
        if validate_json_dict(item, required_keys) is None:
            print(f"Invalid dictionary at index {index}.")
            return None

    return data