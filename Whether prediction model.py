import math


def validinput(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = float(input(prompt))
            if (min_val is not None and value < min_val) or (max_val is not None and value > max_val):
                print(f"Enter a value betwenn {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("please enter a valid number.")

class whether:
    def __init__(self):
        self.Tmax = []
        self.Tmin = []
        self.Rhpeak = []
        self.Pres = []
        self.Cloud = []
        self.Precip = []

    def add_day(self, tmax, tmin, rh, pres, cloud, precip):
        self.Tmax.append(tmax)
        self.Tmin.append(tmin)
        self.Rhpeak.append(rh)
        self.Pres.append(pres)
        self.Cloud.append(cloud)
        self.Precip.append(precip)

    def softmax(self,scores):
        exp_scores = [math.exp(s) for s in scores]
        total = sum(exp_scores)
        return [s / total for s in exp_scores]
    
    def predict_probability(self):
        Tavg = sum(self.Tmax) / len(self.Tmax)
        Tminavg = sum(self.Tmin) / len(self.Tmin)
        Rhavg = sum(self.Rhpeak) / len(self.Rhpeak)
        Deltap = self.Pres[-1] - sum(self.Pres) / len(self.Pres)
        cloudavg = sum(self.Cloud) / len(self.Cloud)
        precipsum = sum(self.Precip)

        Tavg_norm = Tavg / 40
        Tminavg_norm = Tminavg / 40
        Rhavg_norm = Rhavg / 100
        cloudavg_norm = cloudavg  
        Deltap_norm = Deltap / 50
        precipsum_norm = precipsum / 50


        score_sunny   = 0.6*Tavg_norm - 0.2*Rhavg_norm - 0.3*cloudavg_norm + 0.1*Deltap_norm
        score_cloudy  = 0.3*Tavg_norm + 0.3*Rhavg_norm + 0.4*cloudavg_norm - 0.05*Deltap_norm
        score_rain    = 0.0*Tavg_norm + 0.5*Rhavg_norm + 0.4*cloudavg_norm - 0.2*Deltap_norm + 0.3*precipsum_norm
        score_storm   = -0.1*Tavg_norm + 0.6*Rhavg_norm + 0.4*cloudavg_norm - 0.3*Deltap_norm + 0.5*precipsum_norm
        score_snow    = -0.5*Tavg_norm + 0.5*Rhavg_norm + 0.3*cloudavg_norm - 0.1*Deltap_norm + 0.2*precipsum_norm
        score_freeze  = -0.2*Tavg_norm + 0.5*Rhavg_norm + 0.3*cloudavg_norm - 0.1*Deltap_norm + 0.2*precipsum_norm

        scores = [score_sunny, score_cloudy, score_rain, score_storm, score_snow, score_freeze]

        whethertypes = ["Sunny", "Cloudy", "Rain", "Storm", "Snow", "Freezing Rain"]
        probs = self.softmax(scores)
        return dict(zip(whethertypes, [round(p*100, 1) for p in probs]))
    
whether = whether()
numday = int(validinput("How mnay days of whteher do you want to input: ", 1))

for i in range(numday):
    print(f"\nDays {i+1}:")
    Temmax = validinput("Max temperture (°C): ")
    Temmin = validinput("Min Tmperture (°C): ")
    rh = validinput("Peak humidty (%): ", 0, 100)
    psea = validinput("ses level pressure (hPa): ")
    clouud = validinput("Cloud cover (0-1): ", 0, 1)
    precip = validinput("Precipitation (mm): ", 0)

    whether.add_day(Temmax ,Temmin, rh, psea, clouud, precip)

probs = whether.predict_probability()
print("\nPredicted whether probablilties")
for wt, p in probs.items():
    print(f"{wt}: {p}%")

most_likley = max(probs, key=probs.get)
print(f"\nMost likley whether: {most_likley}")
