from .defaults import DEFAULT_SETTINGS

_settings = DEFAULT_SETTINGS.copy()

def get_settings():
    return _settings

def get(path, default=None):
    value = _settings
    for key in path.split("."):
        value = value.get(key)
        if value is None:
            return default
    return value
