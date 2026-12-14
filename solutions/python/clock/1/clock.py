"""
self.assertEqual(repr(Clock(12, 0)), "Clock(12, 0)")
        self.assertEqual(str(Clock(8, 0)), "08:00")
        self.assertEqual(str(Clock(25, 0)), "01:00")

"""

class Clock:
    def __init__(self, hour, minute):
        self.hour = hour
        self.minute = minute

    def __repr__(self):

        return f"Clock({self.hour}, {self.minute})"

    def __str__(self):
        """
        str converts to military time
        0 -> 24

        hours do not carryover past 24
        minutes carryover past 59
        """
        hours_carried = self.minute // 60
        hour_within = (hours_carried + self.hour) % 24
        minutes_remaining = self.minute % 60
        display_min = '0' + f"{minutes_remaining}" if minutes_remaining < 10 else f"{minutes_remaining}"
        display_hour = '0' + f"{hour_within}" if hour_within < 10 else f"{hour_within}"
        return f"{display_hour}:{display_min}"
    
    def __eq__(self, other):
        hours_carried = self.minute // 60
        hour_within = (hours_carried + self.hour) % 24
        minutes_remaining = self.minute % 60
        display_min = '0' + f"{minutes_remaining}" if minutes_remaining < 10 else f"{minutes_remaining}"
        display_hour = '0' + f"{hour_within}" if hour_within < 10 else f"{hour_within}"
        
        return f"Clock({display_hour}, {display_min})" == other


    def __add__(self, minutes):
        hours_carried = (minutes + self.minute) // 60
        hour_within = (hours_carried + self.hour) % 24
        minutes_remaining = (minutes + self.minute) % 60
        display_min = '0' + f"{minutes_remaining}" if minutes_remaining < 10 else f"{minutes_remaining}"
        display_hour = '0' + f"{hour_within}" if hour_within < 10 else f"{hour_within}"
        return f"{display_hour}:{display_min}"
    
    def __sub__(self, minutes):
        hours_carried = (self.minute - minutes) // 60
        hour_within = (hours_carried + self.hour) % 24
        minutes_remaining = (self.minute - minutes) % 60
        display_min = '0' + f"{minutes_remaining}" if minutes_remaining < 10 else f"{minutes_remaining}"
        display_hour = '0' + f"{hour_within}" if hour_within < 10 else f"{hour_within}"
        return f"{display_hour}:{display_min}"
