import random
import psutil
import os
import pathlib
import platform
import time

def cleanup(path, type, method):
    def pathlib_cleanup(path, type):
        for file in pathlib.Path(path).rglob(f'*.{type}'):
            os.remove(file)
    def os_cleanup(path, type):
        for file in os.listdir(path):
            if file.endswith(f'.{type}'):
                os.remove(os.path.join(path, file))
    for file in pathlib.Path(path).rglob(f'*.{type}'):
        os.remove(file)
    if method == 'pathlib':
        pathlib_cleanup(path, type)
    elif method == 'os':
        os_cleanup(path, type)
    elif method == 'path-os' or method == 'os-path':
        pathlib_cleanup(path, type)
        os_cleanup(path, type)
    else:
        log.error(f"Invalid method: {method}. Please use 'pathlib', 'os', or 'path-os'/'os-path'.")