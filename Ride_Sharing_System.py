        self.drivers[driver_id] = Driver(driver_id, name)
        print("Driver registered!")
    def request_ride(self, passenger):
        driver = next(
            (d for d in self.drivers.values() if d.available),
    elif choice == "4":
        system.display_rides()
    elif choice == "5":
        break
