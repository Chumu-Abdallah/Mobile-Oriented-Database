import math
from kivy.clock import Clock

# Official IAA campus coordinates
CAMPUS_LATITUDE = -3.41372
CAMPUS_LONGITUDE = 36.71019
# Allowed campus radius
CAMPUS_RADIUS = 200

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate distance between two GPS coordinates
    using the Haversine formula.
    Returns distance in meters.
    """
    earth_radius = 6371000

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return earth_radius * c

class GPSService:

    def __init__(self, callback):
        self.callback = callback
        self.gps = None
        self.is_running = False

    def start(self):
        if self.is_running:
            return
        try:
            from plyer import gps
            self.gps = gps
            self.gps.configure(on_location=self.on_location,on_status=self.on_status)
            self.gps.start(minTime=1000,minDistance=1)
            self.is_running = True
        except Exception as error:
            Clock.schedule_once(lambda dt: self.callback(None, None, None,f"GPS error: {error}"))

    def on_location(self, **kwargs):
        latitude = kwargs.get("lat")
        longitude = kwargs.get("lon")
        if latitude is None or longitude is None:
            return
        accuracy = kwargs.get("accuracy")

        latitude = float(latitude)
        longitude = float(longitude)

        distance = calculate_distance(CAMPUS_LATITUDE,CAMPUS_LONGITUDE,latitude,longitude)

        # Check GPS accuracy
        if accuracy is None or float(accuracy) > 50:
            status = "GPS accuracy is too low. Please wait."
        elif distance <= CAMPUS_RADIUS:
            status = "on campus."
        else:
            status = "off campus."
        Clock.schedule_once(
            lambda dt: self.callback(float(latitude),float(longitude),distance,status,accuracy)
        )

    def on_status(self, stype, status):
        print("GPS status:", stype, status)
    def stop(self):
        if self.gps:
            try:
                self.gps.stop()
            except Exception:
                pass

        self.is_running = False    