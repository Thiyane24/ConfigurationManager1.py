test_settings = {
    'theme': 'dark',
    'notifications': 'on',
    'brightness': 'high',
}

settings1 = {}


def add_setting(setting_dict, setting_tuple):
    key = setting_tuple[0].lower()
    value = setting_tuple[1].lower()

    if key in setting_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        setting_dict[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"


add_result = add_setting(test_settings, ('THEME', 'dark'))
add_result1 = add_setting({'theme': 'light'}, ('Volume', 'high'))
print(add_result1)
print(add_result)
print(test_settings)


def update_setting(setting_dict, setting_tuple):
    key = setting_tuple[0].lower()
    value = setting_tuple[1].lower()

    if key in setting_dict:
        setting_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


update_result = update_setting(test_settings, ('Theme', 'Dark'))
print(update_result)
print(test_settings)


def delete_setting(setting_dict, key):
    key = key.lower()

    if key in setting_dict:
        del setting_dict[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"


delete_result = delete_setting(test_settings, 'Volume')
print(delete_result)
print(test_settings)


def view_settings(setting_dict):
    if not setting_dict:
        return "No settings available."

    result2 = "Current User Settings:\n"

    for key, value in setting_dict.items():
        capitalized_key = key.capitalize()
        result2 += f"{capitalized_key}: {value}\n"

    return result2


view_result = view_settings(test_settings)
view1_result = view_settings(settings1)

print(view1_result)
print(view_result)

