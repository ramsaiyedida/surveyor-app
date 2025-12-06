from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, NoTransition
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.scrollview import MDScrollView
from kivymd.theming import ThemeManager
from kivymd.uix.dialog import MDDialog
from kivymd.uix.list import OneLineListItem, TwoLineListItem
from kivy.properties import StringProperty, ObjectProperty, BooleanProperty
from kivy.clock import Clock
from kivy.utils import platform
from kivy.core.window import Window

# Import screens
from screens.login_screen import LoginScreen
from screens.surveyor_screen import SurveyorScreen
from screens.admin_screen import AdminScreen

# Import API client
from api.api_client import APIClient

class SurveyorApp(MDApp):
    api_client = ObjectProperty(None)
    current_user = ObjectProperty(None)
    
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Dark"
        
        # Initialize API client
        self.api_client = APIClient("http://192.168.1.178:5004")  # Update with your server IP
        
        # Create screen manager
        sm = ScreenManager(transition=NoTransition())
        
        # Add screens
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(SurveyorScreen(name='surveyor'))
        sm.add_widget(AdminScreen(name='admin'))
        
        return sm
    
    def on_start(self):
        # Request permissions on Android
        if platform == 'android':
            from android.permissions import request_permissions, Permission
            request_permissions([Permission.ACCESS_FINE_LOCATION, Permission.ACCESS_COARSE_LOCATION])
    
    def logout(self):
        self.api_client.logout()
        self.current_user = None
        self.root.current = 'login'

if __name__ == '__main__':
    SurveyorApp().run()