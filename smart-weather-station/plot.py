import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv", comment="#")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)

ax1.plot(df["time_s"], df["temp"], color="red")
ax1.axhline(35, color="black", linestyle="--", label="Alert limit (35 C)")
ax1.set_ylabel("Temperature (C)")
ax1.set_title("Smart Weather Station")
ax1.legend()

ax2.plot(df["time_s"], df["humidity"], color="blue")
ax2.set_ylabel("Humidity (%)")
ax2.set_xlabel("Time (s)")

plt.tight_layout()
plt.savefig("graph.png", dpi=150)
plt.show()

print("Max temp:", df["temp"].max())
print("Min temp:", df["temp"].min())
print("Average temp:", round(df["temp"].mean(), 2))
print("Readings above limit:", (df["temp"] > 35).sum())