test_settings = {'theme': 'light',
'notifications': 'enabled',
'volume': 'high'}

def add_setting(test_settings, pairs):
	key, value = pairs
	key = key.lower()
	value = value.lower()

	if key in test_settings:
		return f"Setting '{key}' already exists! Cannot add a new setting with this name."
	else:
		test_settings[key] = value
		return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(test_settings, pairs):
	key, value = pairs
	key = key.lower()
	value = value.lower()

	if key in test_settings:
		test_settings[key] = value
		return f"Setting '{key}' updated to '{value}' successfully!"
	else:
		return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(test_settings, key):
	key = key.lower()
	if key in test_settings:
		del test_settings[key]
		return f"Setting '{key}' deleted successfully!"
	else:
		return f"Setting not found!"


def view_settings(test_settings):
    if not test_settings:
        return f"No settings available."
    else:
        output = []
        for key, value in test_settings.items():
            key = key.capitalize()
            outputs = f"{key}: {value}"
            output.append(outputs)

        return 'Current User Settings:\n' + '\n'.join(output) + '\n'
