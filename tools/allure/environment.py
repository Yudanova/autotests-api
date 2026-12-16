import platform
import sys

from config import settings


def create_allure_environment_file():
    # Create a list of items in {key}={value} format
    items = [f'{key}={value}' for key, value in settings.model_dump().items()]
    items.append(f'os_info={platform.system()}, {platform.release()}')
    items.append(f'python_version={sys.version}')


    # Join all items into a single string separated by newlines
    properties = '\n'.join(items)

    # Open file for writing ./allure-results/environment.properties
    with open(settings.allure_results_dir.joinpath('environment.properties'), 'w+') as file:
        file.write(properties)  # Write the variables to the file
