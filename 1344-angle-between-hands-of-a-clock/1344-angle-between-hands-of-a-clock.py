class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        # hour_angle = 0 if hour == 12 else (hour/12)*360
        # minute_angle = (minutes/60)*360
        # if minute_angle > hour_angle:
        #     angle_between = abs(abs(hour_angle-minute_angle)-(minutes/60)*30)
        # else:
        #     angle_between = abs(abs(hour_angle-minute_angle)+(minutes/60)*30)

        # return angle_between if angle_between <=180 else (360-angle_between)

        hour_angle = 0 if hour == 12 else (hour/12)*360
        act_hour_angle = hour_angle + (minutes/60)*30
        minute_angle = (minutes/60)*360
        angle_between = abs(act_hour_angle-minute_angle)
        return angle_between if angle_between <=180 else (360-angle_between)


        