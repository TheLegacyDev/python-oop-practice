class Thermostat:
    
    def __init__(self, target_temp, last_izm):
        self.target_temp = target_temp
        self.last_izm = last_izm
        self.heating = False
     
    def update_temperature(self, value):
        self.last_izm = value
    
        if value < self.target_temp - 0.5:
            self.heating = True

        if value > self.target_temp + 0.5:
            self.heating = False

    def change_target_temp(self, new_temp):
        self.target_temp = new_temp

        if self.last_izm < self.target_temp - 0.5:
            self.heating = True
        
        if self.last_izm > self.target_temp + 0.5:
            self.heating = False

    def result(self):
        return {
            "target": self.target_temp,
            "last": self.last_izm,
            "heating": self.heating
        }

t = Thermostat(22, 21.4)

print(f"Цель - {t.target_temp} градусов, нагрев - {t.heating}")

for val in [21.4, 21.8, 22.5, 22.6]:
    t.update_temperature(val)
    print(f"Измерение {val} градусов -> нагрев:{'включен' if t.heating else 'выключен'}")

t.change_target_temp(24)

print(f"Новая цель {t.target_temp} градусов -> нагрев:{'включен' if t.heating else 'выключен'}")
