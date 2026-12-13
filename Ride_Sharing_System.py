        self.drivers[driver_id] = Driver(driver_id, name)
        print("Driver registered!")
    def request_ride(self, passenger):
        driver = next(
