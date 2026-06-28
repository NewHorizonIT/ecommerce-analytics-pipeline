
def validate_data(data):
    """
    Validates the input data.

    Args:
        data (dict): The data to be validated.

    Returns:
        bool: True if the data is valid, False otherwise.
    """
    # Example validation logic
    if not isinstance(data, dict):
        return False
    if 'name' not in data or not isinstance(data['name'], str):
        return False
    if 'age' not in data or not isinstance(data['age'], int) or data['age'] < 0:
        return False
    return True