import requests

API_BASE_URL = "http://127.0.0.1:5000/api"

def upload_file(file):
    files = {'file': (file.name, file, file.type)}
    try:
        response = requests.post(f"{API_BASE_URL}/upload", files=files)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {'error': str(e)}

def analyze_document(file_id):
    try:
        response = requests.get(f"{API_BASE_URL}/analyze/{file_id}")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {'error': str(e)}

def get_history():
    try:
        response = requests.get(f"{API_BASE_URL}/history")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return []
