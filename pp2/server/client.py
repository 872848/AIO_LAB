import requests
import json

DEFAULT_HEADERS = {'Content-Type': 'application/json'}

def get_json(url, params=None, timeout=5):
    try:
        r = requests.get(url, params=params, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {'error': str(e), 'url': url}

def post_json(url, payload, timeout=5):
    try:
        r = requests.post(url, json=payload, headers=DEFAULT_HEADERS, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {'error': str(e), 'url': url, 'payload': payload}
