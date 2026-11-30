"""Exercise 3: Weather report (solution)"""

import ex02_temperature as temperature

forecast = {"Mon": 18, "Tue": 21.5, "Wed": 15}

for day, celsius in forecast.items():
    fahrenheit = temperature.to_fahrenheit(celsius)
    print(f"{day}: {celsius}°C is {fahrenheit}°F")
