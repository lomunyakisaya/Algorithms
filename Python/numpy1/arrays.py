import numpy as np
import matplotlib.pyplot as plt
x = np.array([])
y = np.array([])
for i in range(50):
    x = np.append(x, i)
    y = np.append(y, i*i)



plt.plot(x, y, "x-.g")
plt.title("Square Numbers")
plt.xlabel("x-Axis")
plt.ylabel("y-Axis")
plt.show()

print(x)
print(y)