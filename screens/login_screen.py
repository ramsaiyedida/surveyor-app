from kivymd.uix.screen import MDScreen
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.toolbar import MDToolbar
from kivymd.uix.dialog import MDDialog
from kivymd.toast import toast
from kivy.properties import ObjectProperty, StringProperty

class LoginScreen(MDScreen):
    username = ObjectProperty(None)
    password = ObjectProperty(None)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.create_ui()
    
    def create_ui(self):
        # Main layout
        layout = MDBoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Toolbar
        toolbar = MDToolbar(title="Surveyor Tracker")
        layout.add_widget(toolbar)
        
        # Form layout
        form_layout = MDBoxLayout(orientation='vertical', spacing=20)
        
        # Username field
        self.username = MDTextField(
            hint_text="Username",
            helper_text="Enter your username",
            helper_text_mode="on_focus",
            icon_left="account",
            size_hint=(1, None),
            height=50
        )
        form_layout.add_widget(self.username)
        
        # Password field
        self.password = MDTextField(
            hint_text="Password",
            helper_text="Enter your password",
            helper_text_mode="on_focus",
            icon_left="lock",
            password=True,
            size_hint=(1, None),
            height=50
        )
        form_layout.add_widget(self.password)
        
        # Login button
        login_button = MDRaisedButton(
            text="Login",
            size_hint=(1, None),
            height=50,
            on_release=self.login
        )
        form_layout.add_widget(login_button)
        
        layout.add_widget(form_layout)
        self.add_widget(layout)
    
    def login(self, *args):
        username = self.username.text
        password = self.password.text
        
        if not username or not password:
            toast("Please enter both username and password")
            return
        
        # Get app instance
        app = self.manager.app
        
        # Try to login
        success, message = app.api_client.login(username, password)
        
        if success:
            # Store user info
            app.current_user = {"username": username}
            
            # Navigate based on user role
            # For simplicity, we'll assume 'admin' is the admin user
            if username == "admin":
                self.manager.current = "admin"
            else:
                self.manager.current = "surveyor"
            
            toast("Login successful")
        else:
            toast(f"Login failed: {message}")