import urllib.request

def get_weather(location: str) -> str:
    """ 
    Fetches the current weather for a given location

    Args:
        location (str) : The city of location name (e.g. "New York" , "Los Angeles")

    Returns:
        str: concise weather information for the specified location
    """

    try:
        url = f"https://wttr.in/{location}?format=3"
        with urllib.request.urlopen(url) as response:
            result = response.read().decode('utf-8').strip()
            return result
    except Exception as e:
        raise f"Error {e}"
