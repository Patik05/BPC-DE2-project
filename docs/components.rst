Component API
=============

The drivers in ``src/`` target MicroPython and physical I2C/GPIO hardware.
Sphinx mocks MicroPython-only modules while importing these drivers to read
their public interfaces; the documentation build does not communicate with
hardware.

BME280 environmental sensor
----------------------------

``BME280`` communicates with a BME280-compatible sensor over an existing
MicroPython ``machine.I2C`` bus. The project wires the sensor to I2C1 at
address ``0x76``.

Create a driver and read values as follows:

.. code-block:: python

   from machine import I2C, Pin
   from bme280 import BME280

   bus = I2C(1, sda=Pin(26), scl=Pin(27), freq=100_000)
   sensor = BME280(bus)
   temperature_c = sensor.temperature()
   pressure_hpa = sensor.pressure()
   humidity_percent = sensor.humidity()

Temperature is returned in degrees Celsius, pressure in hPa, and humidity in
percent. ``read_values()`` returns a tuple of temperature, humidity, pressure,
and estimated altitude, in that order. The raw read methods return uncalibrated
sensor readings; the ``read_temperature()``, ``read_pressure()``, and
``read_humidity()`` methods return compensated values in the driver's native
integer units.

.. autoclass:: bme280.BME280
   :members:

HC-SR04 ultrasonic distance sensor
-----------------------------------

``HCSR04`` uses one output pin for the trigger and one input pin for the echo.
The echo pin must be protected with a 1 kOhm resistor when used with the
project's Raspberry Pi Pico WH wiring. The default echo timeout is based on
the sensor's approximate maximum range. The project uses a 30,000
microsecond timeout.

.. code-block:: python

   from hcsr04 import HCSR04

   sensor = HCSR04(trigger_pin=2, echo_pin=3, echo_timeout_us=30_000)
   distance_cm = sensor.distance_cm()
   distance_mm = sensor.distance_mm()

Distances are returned as a float in centimetres or an integer in millimetres.
Pulse timeouts are represented by a maximum-range reading by this driver;
hardware I/O errors may raise ``OSError``.

.. autoclass:: hcsr04.HCSR04
   :members:

SH1106 OLED display
--------------------

``SH1106_I2C`` draws into a MicroPython frame buffer and sends it to the
display over I2C. The project uses a 128 by 64 display at address ``0x3C``.
The constructor expects an already-created ``machine.I2C`` object. Its
``addr`` argument selects the I2C address; ``width`` and ``height`` configure
the framebuffer, while the display transfer implementation targets the
driver's 128 by 64 panel dimensions.

.. code-block:: python

   from machine import I2C, Pin
   from sh1106 import SH1106_I2C

   bus = I2C(0, sda=Pin(4), scl=Pin(5), freq=400_000)
   display = SH1106_I2C(bus)
   display.fill(0)
   display.text("Distance: 42 cm", 0, 0)
   display.show()

The class inherits drawing methods such as ``fill``, ``text``, ``pixel``,
``rect``, and ``fill_rect`` from ``framebuf.FrameBuffer``. Call ``show()``
after drawing to transfer the buffer to the display.

.. autoclass:: sh1106.SH1106_I2C
   :members:

The module-level ``demo()`` function is a hardware demonstration and is not
run as part of the documentation build.
