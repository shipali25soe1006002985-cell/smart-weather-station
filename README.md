# Smart Weather Station (ESP32 simulation)

Reads temperature and humidity, shows them on an LCD,
and turns on an LED when temperature goes above 35 C.
Readings are logged and plotted with Python.
Built and tested in the Wokwi simulator. Sensor data is simulated.

## Parts
ESP32, DHT22 sensor, 16x2 I2C LCD, LED, 220 ohm resistor

## How it works
1. The ESP32 reads the DHT22 every 2 seconds.
2. Values show on the LCD and print to serial as CSV.
3. If temperature > 35 C, the LED turns on.
4. plot.py reads data.csv and draws graph.png.

## Design choices
- TEMP_LIMIT is a named constant, so the limit is changed in one place.
- isnan() check: if the sensor fails, the code skips that reading
  instead of showing garbage or silently breaking the alert.
- millis() / 1000 converts milliseconds to seconds for the time column.

## Images
![circuit](circuit.png)
![alert](alert.png)
![graph](graph.png)

## Run the plot
pip install pandas matplotlib
python plot.py
