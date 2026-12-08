
import numpy as np
import matplotlib.pyplot as plt
import requests

# API endpoint
api = "https://api.frankfurter.dev/v2/rates?from=2026-12-01&quotes=kes"

# Send GET request
response = requests.get(api)

# Create empty NumPy arrays
x = np.array([])
y = np.array([])

if response.status_code == 200:

    # Extract JSON data
    data = response.json()

    # Loop through the response
    for items in data:

        # Extract rate
        rate = items["rate"]

        # Extract and clean date
        date = items["date"]
        date2 = date.replace("-", "")
        date3 = date2[6:]
        clean_date = int(date3)

        # Append values to arrays
        x = np.append(x, clean_date)
        y = np.append(y, rate)

    print(f"X is {x}")
    print(f"Y is {y}")

    # Plot the data
    plt.figure(figsize=(10, 5))
    plt.plot(x, y, "x-.g", label="USD Exchange Rate")

    plt.xlabel("Date")
    plt.ylabel("Exchange Rate (USD)")
    plt.title("USD - EURO Exchange Rate Over Time")

    plt.legend()
    plt.grid(True)

    plt.show()

else:
    print(f"Request failed: {response.status_code}")
