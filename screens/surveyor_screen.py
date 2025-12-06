from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.toolbar import MDToolbar
from kivymd.uix.card import MDCard
from kivymd.toast import toast
from kivy.properties import StringProperty, ObjectProperty, BooleanProperty
from kivy.clock import Clock
from kivy.utils import platform
from kivy.logger import Logger
from utils.location_service import LocationService

class SurveyorScreen(MDScreen):
    status_text = StringProperty("Initializing...")
    last_update = StringProperty("Never")
    tracking_active = BooleanProperty(False)
    location_service = ObjectProperty(None)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.create_ui()
        self.location_service = LocationService()
        self.location_service.bind(on_location=self.on_location_update)
    
    def create_ui(self):
        # Main layout
        layout = MDBoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Toolbar
        toolbar = MDToolbar(
            title="Surveyor Dashboard",
            right_action_items=[["logout", lambda x: self.logout()]]
        )
        layout.add_widget(toolbar)
        
        # Status card
        status_card = MDCard(
            orientation='vertical',
            padding=20,
            spacing=10,
            size_hint=(1, None),
            height=150
        )
        
        status_card.add_widget(
            MDLabel(
                text="Location Tracking Status",
                halign="center",
                theme_text_color="Secondary",
                size_hint=(1, None),
                height=30
            )
        )
        
        self.status_label = MDLabel(
            text=self.status_text,
            halign="center",
            size_hint=(1, None),
            height=30
        )
        status_card.add_widget(self.status_label)
        
        self.update_label = MDLabel(
            text=f"Last Update: {self.last_update}",
            halign="center",
            theme_text_color="Secondary",
            size_hint=(1, None),
            height=30
        )
        status_card.add_widget(self.update_label)
        
        layout.add_widget(status_card)
        
        # Control buttons
        buttons_layout = MDBoxLayout(
            orientation='horizontal',
            spacing=20,
            size_hint=(1, None),
            height=50
        )
        
        self.start_button = MDRaisedButton(
            text="Start Tracking",
            on_release=self.start_tracking
        )
        buttons_layout.add_widget(self.start_button)
        
        self.stop_button = MDRaisedButton(
            text="Stop Tracking",
            on_release=self.stop_tracking,
            disabled=True
        )
        buttons_layout.add_widget(self.stop_button)
        
        layout.add_widget(buttons_layout)
        
        # Location info card
        location_card = MDCard(
            orientation='vertical',
            padding=20,
            spacing=10,
            size_hint=(1, None),
            height=150
        )
        
        location_card.add_widget(
            MDLabel(
                text="Current Location",
                halign="center",
                theme_text_color="Secondary",
                size_hint=(1, None),
                height=30
            )
        )
        
        self.location_label = MDLabel(
            text="Waiting for location...",
            halign="center",
            size_hint=(1, None),
            height=90
        )
        location_card.add_widget(self.location_label)
        
        layout.add_widget(location_card)
        
        self.add_widget(layout)
    
    def on_enter(self, *args):
        # Start tracking when screen is entered
        self.start_tracking()
    
    def on_leave(self, *args):
        # Stop tracking when leaving screen
        self.stop_tracking()
    
    def start_tracking(self, *args):
        if self.tracking_active:
            return
        
        try:
            # Start location tracking
            self.location_service.start()
            self.tracking_active = True
            self.status_text = "Tracking active"
            self.start_button.disabled = True
            self.stop_button.disabled = False
            toast("Location tracking started")
        except Exception as e:
            Logger.error(f"Error starting tracking: {str(e)}")
            toast(f"Error: {str(e)}")
    
    def stop_tracking(self, *args):
        if not self.tracking_active:
            return
        
        try:
            # Stop location tracking
            self.location_service.stop()
            self.tracking_active = False
            self.status_text = "Tracking stopped"
            self.start_button.disabled = False
            self.stop_button.disabled = True
            toast("Location tracking stopped")
        except Exception as e:
            Logger.error(f"Error stopping tracking: {str(e)}")
            toast(f"Error: {str(e)}")
    
    def on_location_update(self, instance, location):
        # Update UI with location info
        self.location_label.text = (
            f"Latitude: {location['latitude']:.6f}\n"
            f"Longitude: {location['longitude']:.6f}\n"
            f"Accuracy: {location['accuracy']:.2f} meters"
        )
        
        # Update last update time
        from datetime import datetime
        self.last_update = datetime.now().strftime("%H:%M:%S")
        self.update_label.text = f"Last Update: {self.last_update}"
        
        # Send location to server
        app = self.manager.app
        success, message = app.api_client.record_location(
            location['latitude'],
            location['longitude'],
            location['accuracy']
        )
        
        if not success:
            Logger.error(f"Failed to record location: {message}")
    
    def logout(self):
        self.stop_tracking()
        app = self.manager.app
        app.logout()