# Sensor and hardware notes

## Components described in the project report

- ESP32: central microcontroller for reading sensors and organizing/transmitting records.
- DHT22: digital temperature and relative-humidity sensor.
- MQ-7: metal-oxide sensor that responds primarily to carbon-monoxide-related gas conditions; requires heater operation, conditioning and calibration.
- MQ-135: metal-oxide sensor with response to a range of gases; not selective for one gas and not a direct standardized AQI measurement without a defined calibrated method.

## Wiring checks before powering the circuit

- Verify the exact board and module pin labels against their datasheets.
- Some MQ modules are powered from 5 V and their analog output may exceed the ESP32 ADC input range. Use an appropriately designed voltage divider or signal-conditioning circuit and verify the pin voltage is within the board limits.
- Check whether the DHT22 breakout already contains a pull-up resistor. A bare sensor may require one between DATA and VCC.
- Confirm a common ground and a suitable power budget for the sensor heaters.
- Do not rely on this prototype for personal safety or emergency gas detection.

The report gives example connection considerations, not a complete verified wiring diagram. Confirm all connections against the actual hardware before implementation.
