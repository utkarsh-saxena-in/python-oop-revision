class SmartLight:
    def __init__(self, name):
        self.name = name
        self.is_on = False
        self.brightness = 0

    def turn_on(self):
        self.is_on = True
        print(f"{self.name} turned ON.")

    def turn_off(self):
        self.is_on = False
        self.brightness = 0
        print(f"{self.name} turned OFF.")

    def set_brightness(self, level):
        if not 0 <= level <= 100:
            print("Brightness must be between 0 and 100.")
            return

        if not self.is_on:
            print("Turn on the light first.")
            return

        self.brightness = level
        print(f"{self.name} brightness set to {level}%.")


class Thermostat:
    def __init__(self, name, temperature=24):
        self.name = name
        self.temperature = temperature

    def set_temperature(self, temperature):
        if not 16 <= temperature <= 30:
            print("Temperature must be between 16 and 30.")
            return

        self.temperature = temperature
        print(f"{self.name} set to {temperature}°C.")


class SmartHome:
    def __init__(self):
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)
        print(f"{device.name} added to Smart Home.")

    def show_devices(self):
        print("\nSMART HOME DEVICES")

        if not self.devices:
            print("No devices connected.")
            return

        for device in self.devices:
            print(device.name)

    def turn_off_all_lights(self):
        for device in self.devices:
            if isinstance(device, SmartLight):
                device.turn_off()


# Creating devices

living_room_light = SmartLight("Living Room Light")
bedroom_light = SmartLight("Bedroom Light")

main_thermostat = Thermostat("Main Thermostat")


# Creating the smart home

home = SmartHome()

home.add_device(living_room_light)
home.add_device(bedroom_light)
home.add_device(main_thermostat)


# Operating devices

living_room_light.turn_on()
living_room_light.set_brightness(75)

bedroom_light.turn_on()
bedroom_light.set_brightness(50)

main_thermostat.set_temperature(22)


# Displaying devices

home.show_devices()


# Turning off all lights

print("\nTURNING OFF ALL LIGHTS")

home.turn_off_all_lights()