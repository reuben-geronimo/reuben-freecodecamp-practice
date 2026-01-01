# add setting to dictionary
def add_setting(settings, key_value):
    if not isinstance(key_value, tuple):
        return "Setting must be inputed as a tuple."
    if len(key_value) != 2:
        return "Tuple must only have two items, (setting, value)."
    
    key, value = key_value
    
    if not isinstance(key, str):
        return "Key must be a string."

    key = key.lower()
    value = value.lower()

    if key in settings.keys():
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

# updating a setting in the dictionary
def update_setting(settings, key_value):
    
    # if the second argument isn't a tuple
    if not isinstance(key_value, tuple):
        return "Setting must be inputed as a tuple."
    if len(key_value) != 2:
        return "Tuple must only have two items, (setting, value)."
    
    key, value = key_value

    if not isinstance(key, str):
        return "Key must be a string."

    key = key.lower()
    value = value.lower()

    if key in settings.keys():
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, key):
    
    if not isinstance(key, str):
        return "Key must be a string."

    key = key.lower()

    if key in settings.keys():
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"


# viewing the settings
def view_settings(settings):
    if len(settings) == 0:
        return "No settings available."
    else:
        string = ''
        for setting in settings.items():
            key, value = setting
            line = f"{key.capitalize()}: {value}\n"
            string += line
        return f"Current User Settings:\n{string}"

# testing
if __name__ == '__main__':
    test_settings = {
        'notifications': 'disabled',
        'volume': 'low',
        'airplane mode': 'on'
    }
    print(add_setting({'theme': 'light'}, ('THEME', 'dark')))
    print(add_setting({'theme': 'light'}, ('volume', 'high')))
    setting = 'Theme'
    print(update_setting({'theme': 'light'}, ('theme', 'dark')))
    print(update_setting({'theme': 'light'}, ('volume', 'high')))
    print(delete_setting({'theme': 'light'}, 'theme'))


