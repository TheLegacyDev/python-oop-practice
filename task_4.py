class DataPlan:
    def __init__(self, size, abon_plata, prevish):
        self.size = size
        self.abon_plata = abon_plata
        self.prevish = prevish
        self._used_mb = 0

    @property
    def used_mb(self):
        return self._used_mb

    @property   
    def remaining_mb(self):
        return max(0, self.size - self._used_mb)

    def consume(self, mb):
        if mb > 0:
            self._used_mb += mb

    def cost(self):
        if self.used_mb <= self.size:
            return self.abon_plata
        else:
            over = self._used_mb - self.size
            return self.abon_plata + (over * self.prevish)
    
    def start_new_month(self):
        self._used_mb = 0
        
plan = DataPlan(size=1000, abon_plata=300, prevish=0.20)

plan.consume(800)
plan.consume(550)

print(f"Расход - {plan._used_mb} mb")
print(f"Остаток - {plan.remaining_mb} mb")
print(f"Плата - {plan.cost()} р.")

plan.start_new_month()
print(f"После нового месяца: Расход - {plan.used_mb} mb, Остаток - {plan.remaining_mb} mb")

