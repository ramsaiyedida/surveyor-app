import requests
import json
from kivy.logger import Logger

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session_id = None
    
    def login(self, username, password):
        try:
            response = self.session.post(
                f"{self.base_url}/login",
                data={"username": username, "password": password}
            )
            
            if response.status_code == 200:
                # Get cookies from response
                cookies = response.cookies.get_dict()
                self.session.cookies.update(cookies)
                return True, "Login successful"
            else:
                return False, "Invalid credentials"
        except Exception as e:
            Logger.error(f"Login error: {str(e)}")
            return False, f"Connection error: {str(e)}"
    
    def logout(self):
        try:
            response = self.session.get(f"{self.base_url}/logout")
            self.session.cookies.clear()
            return True
        except Exception as e:
            Logger.error(f"Logout error: {str(e)}")
            return False
    
    def record_location(self, latitude, longitude, accuracy):
        try:
            data = {
                "latitude": latitude,
                "longitude": longitude,
                "accuracy": accuracy
            }
            
            response = self.session.post(
                f"{self.base_url}/api/location",
                json=data
            )
            
            if response.status_code == 201:
                return True, response.json()
            else:
                return False, response.json().get('message', 'Unknown error')
        except Exception as e:
            Logger.error(f"Location recording error: {str(e)}")
            return False, f"Connection error: {str(e)}"
    
    def get_active_surveyors(self):
        try:
            response = self.session.get(f"{self.base_url}/api/active_surveyors")
            
            if response.status_code == 200:
                return True, response.json()
            else:
                return False, response.json().get('message', 'Unknown error')
        except Exception as e:
            Logger.error(f"Get active surveyors error: {str(e)}")
            return False, f"Connection error: {str(e)}"
    
    def get_user_sessions(self, user_id):
        try:
            response = self.session.get(f"{self.base_url}/api/user/{user_id}/sessions")
            
            if response.status_code == 200:
                return True, response.json()
            else:
                return False, response.json().get('message', 'Unknown error')
        except Exception as e:
            Logger.error(f"Get user sessions error: {str(e)}")
            return False, f"Connection error: {str(e)}"