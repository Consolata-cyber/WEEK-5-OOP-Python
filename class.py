class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery += amount
        print(f"{self.brand} {self.model} charged. Battery at {self.battery}%.")

    def get_battery(self):
        return self.battery

class iPhone(Smartphone):
    def __init__(self, model, battery, face_id=True):
        super().__init__("Apple", model, battery)
        self.face_id = face_id

    def unlock(self): 
        if self.face_id:
            print(f"{self.model} unlocked with Face ID.")
        else:
            print(f"{self.model} unlocked with passcode.")

    def call(self, number):
        print(f"Using FaceTime to call {number} on {self.model} 📱")


phone1 = Smartphone("OPPO", "Find X5", 70)
phone1.call("0704888112")
phone1.charge(20)

iphone = iPhone("iPhone 11", 85)
iphone.call("0722409194")
iphone.unlock()
print("Battery:", iphone.get_battery(), "%")
