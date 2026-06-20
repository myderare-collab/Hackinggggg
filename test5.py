def add_setting(dictionary_settings, pair_settings):
    key, value = pair_settings
    
    key = key.lower()
    value = value.lower()

    if key in dictionary_settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    dictionary_settings[key.lower()] = value.lower()
    return f"Setting '{key}' added with value '{value}' successfully!" 


def update_setting(dictionary_settings, pair_settings):
    key, value = pair_settings
    
    key = key.lower()
    value = value.lower()
    
    if key in dictionary_settings:
        dictionary_settings[key.lower()] = value.lower()
        return f"Setting '{key}' updated to '{value}' successfully!"

    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(dictionary_settings, key):
    key = key.lower()
    if key in dictionary_settings:
        del dictionary_settings[key]
        return f"Setting '{key}' deleted successfully!"
    
    return "Setting not found!"

def view_settings(dictionary_settings):
    if not dictionary_settings:
        return "No settings available."
    
    result = "Current User Settings:\n" 
    for key, value in dictionary_settings.items():
        result += f"{key.capitalize()}: {value}\n"
        
        
    return result

        
test_settings = {
    'theme' : 'dark',
    'idiom' : 'English',
    'notifications' : 'enabled',
    'volume' : 'high'
}

