
def anlayze_uniqueness(data):
    """
    Analyze the uniqueness of the given data.

    Parameters:
    data (list): A list of elements to analyze.

    Returns:
    dict: A dictionary containing the count of unique elements and their frequencies.
    """
    unique_elements = set(data)
    frequency = {element: data.count(element) for element in unique_elements}
    
    return {
        'unique_count': len(unique_elements),
        'frequencies': frequency
    }