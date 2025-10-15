import os, yaml

def load_config():
    env = os.getenv('ENV', 'test')
    path = os.path.join('config', f'{env}.yaml')
    with open(path) as f:
        return yaml.safe_load(f)
