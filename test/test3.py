class Order:
    def __init__(self, user_id=None,car_id=None,date_start=None,date_end=None):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True