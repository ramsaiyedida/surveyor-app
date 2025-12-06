from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.toolbar import MDToolbar
from kivymd.uix.card import MDCard
from kivymd.uix.list import OneLineListItem, TwoLineListItem
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.tab import MDTabsBase, MDTabs
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.toast import toast
from kivy.properties import StringProperty, ObjectProperty, ListProperty
from kivy.clock import Clock
from kivy.logger import Logger
from kivy.uix.screenmanager import ScreenManagerException

class Tab(MDFloatLayout, MDTabsBase):
    pass

class AdminScreen(MDScreen):
    surveyors = ListProperty([])
    active_surveyors = ListProperty([])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.create_ui()
        Clock.schedule_interval(self.update_active_surveyors, 30)  # Update every 30 seconds
    
    def create_ui(self):
        # Main layout
        layout = MDBoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Toolbar
        toolbar = MDToolbar(
            title="Admin Dashboard",
            right_action_items=[["logout", lambda x: self.logout()]]
        )
        layout.add_widget(toolbar)
        
        # Tabs
        tabs = MDTabs(id="tabs")
        
        # Active Surveyors Tab
        active_tab = Tab(title="Active Surveyors")
        active_layout = MDBoxLayout(orientation='vertical', spacing=10)
        
        # Refresh button
        refresh_button = MDRaisedButton(
            text="Refresh",
            size_hint=(1, None),
            height=50,
            on_release=self.update_active_surveyors
        )
        active_layout.add_widget(refresh_button)
        
        # Active surveyors list
        self.active_surveyors_scroll = MDScrollView()
        self.active_surveyors_list = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=5
        )
        self.active_surveyors_list.bind(minimum_height=self.active_surveyors_list.setter('height'))
        self.active_surveyors_scroll.add_widget(self.active_surveyors_list)
        active_layout.add_widget(self.active_surveyors_scroll)
        
        active_tab.add_widget(active_layout)
        tabs.add_widget(active_tab)
        
        # All Surveyors Tab
        all_tab = Tab(title="All Surveyors")
        all_layout = MDBoxLayout(orientation='vertical', spacing=10)
        
        # Surveyors list
        self.surveyors_scroll = MDScrollView()
        self.surveyors_list = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=5
        )
        self.surveyors_list.bind(minimum_height=self.surveyors_list.setter('height'))
        self.surveyors_scroll.add_widget(self.surveyors_list)
        all_layout.add_widget(self.surveyors_scroll)
        
        all_tab.add_widget(all_layout)
        tabs.add_widget(all_tab)
        
        layout.add_widget(tabs)
        self.add_widget(layout)
    
    def on_enter(self, *args):
        # Load data when screen is entered
        self.update_active_surveyors()
        self.load_surveyors()
    
    def update_active_surveyors(self, *args):
        app = self.manager.app
        success, data = app.api_client.get_active_surveyors()
        
        if success:
            self.active_surveyors = data.get('active_surveyors', [])
            self.refresh_active_surveyors_list()
        else:
            Logger.error(f"Failed to get active surveyors: {data}")
            toast(f"Error: {data}")
    
    def refresh_active_surveyors_list(self):
        # Clear existing items
        self.active_surveyors_list.clear_widgets()
        
        if not self.active_surveyors:
            self.active_surveyors_list.add_widget(
                MDLabel(
                    text="No active surveyors",
                    halign="center",
                    theme_text_color="Secondary",
                    size_hint=(1, None),
                    height=40
                )
            )
            return
        
        # Add surveyors to list
        for surveyor in self.active_surveyors:
            item = TwoLineListItem(
                text=surveyor['username'],
                secondary_text=(
                    f"Last seen: {surveyor['timestamp']}\n"
                    f"Location: {surveyor['latitude']:.6f}, {surveyor['longitude']:.6f}\n"
                    f"Accuracy: {surveyor['accuracy']:.2f} meters"
                ),
                size_hint_y=None,
                height=80
            )
            self.active_surveyors_list.add_widget(item)
    
    def load_surveyors(self):
        # This would load all surveyors from the API
        # For simplicity, we'll just show a placeholder
        self.surveyors_list.clear_widgets()
        
        # Add placeholder items
        surveyors = ["srikanth", "surveyor2", "surveyor3"]  # This should come from API
        
        for surveyor in surveyors:
            item = OneLineListItem(
                text=surveyor,
                size_hint_y=None,
                height=40
            )
            self.surveyors_list.add_widget(item)
    
    def logout(self):
        app = self.manager.app
        app.logout()