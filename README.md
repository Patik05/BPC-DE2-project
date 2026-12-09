# BPC-DE2-project: Ultrasonic distance instrument
Project for the bachelor subject Digital Electronics 2, 2026 <br>


## Team members and the work
| Name | Responsibility |
| :--- | :------------- |
| [Patrik Malý](https://github.com/Patik05) | Responsible for the documentation, block diagram. |
| [David Kovář](https://github.com/Lidong9) | Responsible for the code and tests, video. |
| [Samuel Adamec](https://github.com/afflorld) | Responsible for the code, circuit diagram, poster. |

## The problem
Modern real-world vehicles (like cars) use sensors in order to detect a possible obstacle in the cars way and warn the driver of a possible colision. But not all situations are ideal and ultrasound sensors can have problems with detection.

##  Main objective/problem
This project measures distance at a steady interval and shows the result via visual near/far indication danger bar on the OLED display. When the distance gets too small then a buzzer makes a noise. Also, the project implements a barometer that changes the ultrasound sensor accuracy when temperature changes.


## Circuit diagram/schematics

| Pin | Device | Description  |
| :--: | :---- |  :----------- |
| GP2  | HY-SRF05 Ultrasound sensor | Trig pin. Starts the measurement. |
| GP3  | HY-SRF05 Ultrasound sensor | Echo pin. Returns the measured signal. |
| GP4  | OLED Display | SDA pin, I2C0. Address 0x3C. |
| GP5  | OLED Display | SCL pin, I2C0. Address 0x3C. |
| GP13 | HW-5108 Buzzer | Signal pin for the buzzer. |
| GP26 | BMP/BME280 Barometric pressure sensor | SDA pin, I2C1. Address 0x76. |
| GP27 | BMP/BME280 Barometric pressure sensor | SCL pin, I2C1. Address 0x76. |
| 3V3  | All devices | 3.3 V power supply. |
| GND  | All devices | Common ground. |
| GP14 | RGB LED | Red color pin |
| GP15 | RGB LED | Green color pin |
| GP16 | RGB LED | Blue color pin |

### Block diagram

```mermaid
flowchart LR
    USB[USB 5 V] --> PICO[Raspberry Pi Pico WH]
    PICO -- "Trig (GP2)" --> US[HY-SRF05<br>Ultrasound sensor]
    US -- "Echo (GP3)" --> PICO
    BMP/BME[BMP/BME280<br>Barometric pressure sensor] -- "I2C1 (GP26/GP27)" --> PICO
    PICO -- "I2C0 (GP4/GP5)" --> OLED[OLED Display]
    PICO -- "GP13" --> BUZ[HW-5108 Buzzer]
    PICO -- "GP14/15/16" --> RGBLED[RGB LED]
```
<br>

### Wiring diagram

![circuit_diagram_image](images/wiring_diagram.png)

## Component tests

Each component was tested on its own with a short script before it was connected to the main program.

### BMP/BME280 Barometric pressure sensor ([bmpbme280_test.py](tests/bmpbme280_test.py))

The script scans the I2C1 bus to check that the sensor is at address `0x76`, then reads the temperature and pressure five times, once per second, and prints them.

### HY-SRF05 Ultrasound sensor ([hcsr04_test.py](tests/hcsr04_test.py))

The script measures the distance ten times, every 0.5 s, and prints it in cm while a hand moves in front of the sensor.

### OLED Display ([sh1106_test.py](tests/sh1106_test.py))

The script scans the I2C0 bus to check that the display is at address `0x3C`, then writes "OLED test OK" on the screen.

### HW-5108 Buzzer ([buzzer_test.py](tests/buzzer_test.py))

The script switches the buzzer pin (GP13) on and off. It is repeated indefinitely, 100 ms on and 100 ms off.

### RGB LED ([rgb_led_test.py](tests/led_test.py))

The script turns on the red (GP14), green (GP15) and blue (GP16) channel one after another, each for one second.

## How to run
- First, it is required to have the latest Micropython firmware in the Pico [MicroPython 1.29.0 pro Pico W](https://micropython.org/download/RPI_PICO_W/).
- Connect the board to the computer via USB and then use the downloaded Micropython extension to connect the board the code editor.
- Copy the contents of src/ folder onto the board except [main.py](src/main.py).
- Open the [main.py](src/main.py) in the editor and run (for VSCode, not simply pressing F5, but instead the "Run" command on the bottom left of the editor)

## Build the Sphinx documentation

The Sphinx source is in [docs/](docs/). To build the HTML documentation
locally, use Python 3 and install the documentation-only dependency in a
virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-docs.txt
python -m sphinx -b html docs docs-site
```

Open [index.html](https://github.com/Patik05/BPC-DE2-project/blob/main/docs/_build/html/index.html) in a browser to read the
generated documentation. On Windows, activate the environment with`.venv\Scripts\activate` instead of the `source` command. (the Sphinx documentation was generated on a Linux operating system.

## Used software
Code runs on Micropython 1.29.0
Used python files:
#### main.py

The function serves to run the main part of the program, using all the project libraries. It defines the time periods used, pins used and how the program should behave.

#### bme280.py

[Imported library](https://randomnerdtutorials.com/micropython-bme280-esp32-esp8266/). It defines the readings on the BME/BMP280 module and helps us get the current temperature.

#### hcsr04.py

[Imported library](https://github.com/rsc1975/micropython-hcsr04). It utilizes the HCSR04 ultrasound sensor and allows to measure distance in either mm or cm, depending on the function used. 

#### sh1106.py

[Imported library](https://github.com/tomas-fryza/esp-micropython/blob/main/modules/sh1106.py) Simplifies the usage of the OLED SH1106 display. 

#### Built-in MicroPython modules

No external packages need to be installed, only the modules built into MicroPython (v1.29.0) are used besides the files from the `src` folder:

| Module | Used in | Purpose |
| :----- | :------ | :------ |
| `machine` (`Pin`, `I2C`, `PWM`, `time_pulse_us`) | main.py, hcsr04.py, sh1106.py | GPIO, I2C buses, PWM for the RGB LED, echo pulse length measurement. |
| `time` / `utime` | main.py, bme280.py, hcsr04.py, sh1106.py | Timing (`ticks_ms`, `ticks_diff`, `ticks_add`, `sleep_ms`, `sleep_us`). |
| `framebuf` | sh1106.py | Frame buffer for drawing text and shapes on the OLED. |

Version of the bundled library: `hcsr04.py` 0.2.1.

### Timing

All time constants are defined at the top of [main.py](src/main.py). The main loop runs every `LOOP_MS` and each task is executed using non-blocking `time.ticks_ms()` comparison.

| Constant | Value | Description |
| :------- | :---: | :---------- |
| `LOOP_MS` | 10 ms | Main loop step, which is also the buzzer timing resolution. |
| `MEAS_PERIOD_MS` | 100 ms | Distance measurement interval (10 Hz), also refreshes the OLED display and RGB LED. |
| `TEMP_PERIOD_MS` | 2000 ms | Temperature read interval of the BMP/BME/BME280 sensor (used to correct the speed of sound). |
| `HOLD_MS` | 500 ms | The last valid distance is kept during short echo dropouts. |
| `BEEP_FAST_MS` | 50 ms | Buzzer on/off time at `NEAR_CM` (10 cm) or closer. |
| `BEEP_SLOW_MS` | 500 ms | Buzzer on/off time at `FAR_CM` (100 cm). In between the time changes linearly; farther than `FAR_CM` the buzzer is silent. |
| `echo_timeout_us` | 30000 us | Echo timeout of the HC-SR04 sensor (30 ms, approx. 5 m); no echo means out of range. |
| I2C0 (OLED) | 400 kHz | Bus frequency of the display. |
| I2C1 (BMP/BME280) | 100 kHz | Bus frequency of the temperature sensor. |
| RGB LED PWM | 1 kHz | PWM frequency of the LED channels. |


## Used hardware
The code runs on the <b>Raspberry Pi Pico WH © 2022</b>.

<img src="images/PICO-WH-2022.webp " alt="raspberry_pico" width="200"/>
<i>The board in question.</i>

It is the main brain that holds the project together. The board itself can supply all the components with the required voltage and pins. 
<br>


<img src="images/ultrasound.png" alt="HY-SRF05_Ultrasound_sensor" width="200"/>
<i>HY-SRF05 Ultrasound sensor</i>

A cheap ultrasound sensor that comes with most microcontroller/microprocessor kits. Its selling point is it ease of use and the cheap price. However, the sensor itself has limted range that in theory works from 2 cm to 400 cm. The longer the range, the less accurate it may be, but for our application it does the job fine.
<br>



<img src="images/OLED_disp.webp " alt="SH1106_OLED_Display" width="200"/>
<i>SH1106 OLED Display</i>

Small OLED display with 4 pins. Again, easy to use. Its easibility of use is also well documented in [doc. Tomas's repository](https://gitlab.fekt.vut.cz/fryza/micropython-course-labs/-/tree/main/lab6-serial?ref_type=heads). The main disadvantage of this module is its small screen. Therefore it does not give us too much room to put information on it.
<br>


<img src="images/buzzer3.3.avif " alt="HW-5108" width="200"/>
<i>HW-5108 Buzzer</i>

Classical buzzer. Our version has three pins and only two were used. It has supply from 3.3V power source and buzzes noise within our hearing range. For our purposes, it work just well.
<br>

<img src="images/barometric_pressure_sensor.png" alt="BMP/BME280" width="200"/>

<i>BMP/BME280 Barometric pressure sensor</i>

Small module with four pins, connected over I2C. The speed of sound changes with air temperature, so the program reads the temperature from this sensor and uses it to calculate the current speed of sound. This makes the distance measured by the ultrasound sensor more accurate.
<br>


<img src="images/rgbled.webp" alt="RGB_LED" width="200"/>

<i>RGB LED</i>
Extra visual danger indicator, that turns red when the distance of the sensor and the measured object gets to low.
<br>

## Poster
[![Project poster](images/poster.png)](images/poster.pdf)

## Showcase video
[Showcase video](https://youtube.com/shorts/WLNbI5G10A0?feature=share)<br>

## Used tools
- Github: Documentation, repository home.
- VSCode: Home edits for the repository.
- [cirkitdesigner](app.cirkitdesigner.com): Circuit diagram
- Claude Opus 5.5

## References
1. Micropython. [Micropython official site](https://micropython.org/)
2. R. Sánchez. [micropython-hcsr04 library](https://github.com/rsc1975/micropython-hcsr04)
3. Random Nerd Tutorials. [MicroPython BME280 library](https://randomnerdtutorials.com/micropython-bme280-esp32-esp8266/)
4. T. Fryza. [sh1106.py, BPC-DE2 course materials](https://github.com/tomas-fryza/esp-micropython/blob/main/modules/sh1106.py)
