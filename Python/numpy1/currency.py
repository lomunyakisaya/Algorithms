import numpy as np
import matplotlib.pyplot as plt
import requests
api = "https://api.frankfurter.dev/v2/rates?from=2026-11-01&quotes=usd"
response = requests.get(api)
x = np.array([])
y = np.array([])
if response.status_code == 200:
    data = response.json()
    for items in data:
        rate = (items["rate"])
        date = (items["date"]).replace("-", "")
        clean_date = int(date)
        x = np.append(x, clean_date)
        print(f"X is {x}")
        y = np.append(y, rate)
print(f"Y is {y}")
plt.plot(x, y, "x-.g")
plt.show()       