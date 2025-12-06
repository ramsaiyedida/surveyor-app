from kivy.properties import ObjectProperty
from kivy.event import EventDispatcher
from kivy.logger import Logger
from kivy.utils import platform
import time

class LocationService(EventDispatcher):
    __events__ = ('on_location', 'on_error')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._provider = None
        self._running = False
    
    def start(self):
        if self._running:
            return
        
        self._running = True
        
        if platform == 'android':
            self._start_android()
        else:
            self._start_desktop()
    
    def stop(self):
        if not self._running:
            return
        
        self._running = False
        
        if platform == 'android':
            self._stop_android()
        else:
            self._stop_desktop()
    
    def _start_android(self):
        try:
            from plyer import gps
            self._provider = gps
            self._provider.configure(on_location=self._on_android_location)
            self._provider.start(minTime=1000, minDistance=0)
            Logger.info("LocationService: Android GPS started")
        except Exception as e:
            Logger.error(f"LocationService: Error starting Android GPS: {str(e)}")
            self.dispatch('on_error', str(e))
    
    def _stop_android(self):
        try:
            if self._provider:
                self._provider.stop()
                Logger.info("LocationService: Android GPS stopped")
        except Exception as e:
            Logger.error(f"LocationService: Error stopping Android GPS: {str(e)}")
    
    def _on_android_location(self, **kwargs):
        if 'lat' in kwargs and 'lon' in kwargs:
            location = {
                'latitude': kwargs['lat'],
                'longitude': kwargs['lon'],
                'accuracy': kwargs.get('accuracy', 0),
                'timestamp': time.time()
            }
            self.dispatch('on_location', location)
    
    def _start_desktop(self):
        try:
            # For desktop testing, we'll simulate location updates
            # In a real app, you might use a different approach
            from kivy.clock import Clock
            self._clock_event = Clock.schedule_interval(self._simulate_location, 5)
            Logger.info("LocationService: Desktop simulation started")
        except Exception as e:
            Logger.error(f"LocationService: Error starting desktop simulation: {str(e)}")
            self.dispatch('on_error', str(e))
    
    def _stop_desktop(self):
        try:
            if hasattr(self, '_clock_event'):
                self._clock_event.cancel()
                Logger.info("LocationService: Desktop simulation stopped")
        except Exception as e:
            Logger.error(f"LocationService: Error stopping desktop simulation: {str(e)}")
    
    def _simulate_location(self, dt):
        # Simulate a location change
        # This is just for testing on desktop
        import random
        location = {
            'latitude': 22.5726 + random.uniform(-0.01, 0.01),
            'longitude': 88.3639 + random.uniform(-0.01, 0.01),
            'accuracy': random.uniform(5, 20),
            'timestamp': time.time()
        }
        self.dispatch('on_location', location)
    
    def on_location(self, location):
        pass
    
    def on_error(self, error):
        pass