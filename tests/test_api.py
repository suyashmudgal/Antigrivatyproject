import requests
import os
import time
import subprocess
import sys

BASE_URL = "http://127.0.0.1:5000/api"

def test_health():
    try:
        resp = requests.get("http://127.0.0.1:5000/health")
        print(f"Health Check: {resp.status_code} - {resp.json()}")
        return resp.status_code == 200
    except Exception as e:
        print(f"Health Check Failed: {e}")
        return False

def test_upload_and_analyze():
    # Create a dummy PDF
    from reportlab.pdfgen import canvas
    dummy_pdf = "test_doc.pdf"
    c = canvas.Canvas(dummy_pdf)
    c.drawString(100, 750, "This is a test document for the AI Analyzer.")
    c.drawString(100, 730, "Q1. What is the purpose of this test?")
    c.drawString(100, 710, "Q2. Does it work correctly?")
    c.save()
    
    try:
        # 1. Upload
        with open(dummy_pdf, 'rb') as f:
            files = {'file': f}
            resp = requests.post(f"{BASE_URL}/upload", files=files)
            
        print(f"Upload: {resp.status_code}")
        if resp.status_code != 201:
            print(resp.text)
            return False
            
        data = resp.json()
        file_id = data['file_id']
        print(f"File ID: {file_id}")
        
        # 2. Analyze
        resp = requests.get(f"{BASE_URL}/analyze/{file_id}")
        print(f"Analyze: {resp.status_code}")
        if resp.status_code != 200:
            print(resp.text)
            return False
            
        analysis = resp.json()
        print("Analysis Result:", analysis)
        
        # Verify content
        if analysis['num_questions'] >= 2:
            print("SUCCESS: Questions detected.")
            return True
        else:
            print("FAILURE: Questions not detected.")
            return False
            
    finally:
        if os.path.exists(dummy_pdf):
            os.remove(dummy_pdf)

if __name__ == "__main__":
    if test_health():
        test_upload_and_analyze()
