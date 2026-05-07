settings = {
    "Theme" : "dark",
    "Notifications" : "Enabled",
    "Volume" : "High"

}

test_settings = {

    "Brightness": "Low",
    "Bluetooth": "Disabled",
    "Airplane Mode" : "Disabled"

}

def add_setting(settings, pair):

    key, value = pair
    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"
    
    

def update_setting(settings, pair):
    key, value = pair
    key = key.lower()
    value = value.lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."



def delete_setting(settings, key):
    key = key.lower()

    
    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"


def view_settings(settings):
    result = "Current User Settings:\n"
    if settings == {}:
        return "No settings available."
    else:
        for key, value in settings.items():
            key = key.capitalize()
            
            result += f"{key.capitalize()}: {value}\n"
            
            

        return result
        

print(view_settings(settings))