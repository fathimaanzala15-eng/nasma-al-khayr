# Nasma Al-Khayr: Hardware Report

## 1. Introduction

Nasma Al-Khayr is our environmental monitoring project for coastal and agricultural areas in Al Dhafra. We want to build a small unit that can keep track of soil moisture, get an idea of how salty the soil is, and listen for boat noise. The wider project also has a water-monitoring part, which uses a light source, a filter and a light sensor.

This report covers the hardware side of the project. It explains what we have so far, what we still need, how we plan to connect everything to the ESP32 and what the finished prototype should look like. We are still at the design stage, so the wiring and pin numbers given here are our plan. They have not been tested on the actual sensors yet.

## 2. Current Stage

So far we have the basic parts needed to start building on the bench: the ESP32 board, a breadboard and jumper wires. The three main sensors have not arrived yet. Table 1 shows the current position.

| **Component**                   | **Status**       | **What it is for**                                           |
|---------------------------------|------------------|--------------------------------------------------------------|
| ESP32 development board         | Available        | Reads the sensors and handles communication                  |
| Breadboard                      | Available        | Lets us build and change the circuit without soldering       |
| Male-to-male jumper wires       | Available        | Connect the ESP32 pins to parts on the breadboard            |
| Capacitive soil moisture sensor | Not yet acquired | Estimates how much moisture is in the soil                   |
| Soil EC sensor with interface   | Not yet acquired | Measures electrical conductivity as an indicator of salinity |
| INMP441 microphone              | Not yet acquired | Captures audio for the boat-noise monitoring feature         |

*Table 1. Component status*

## 3. The ESP32 board

We chose to build the prototype around an ESP32 (a DevKit V1 or compatible board). It takes the readings from each sensor, processes them, applies simple threshold or status checks and then passes the results on to our dashboard.

It suits this project because one board covers most of what we need. It has analog inputs for the moisture sensor, I²S for the microphone and I²C in case we add the TSL2591 light sensor. It also has Wi-Fi and Bluetooth built in. While we are testing, we can simply power it from a laptop over USB and read the values through the serial connection, then move to wireless once the readings are reliable.

### Photos of our board

![A close up of a computer chip](images/image1.png)

*Figure 1. ESP32 board, top view*

![A white circuit board with holes](images/image2.png)
*Figure 2. Bread board board, top view*

![A circuit board with a microchip](images/image3.png)

*Figure 3. ESP32 board, close-up of the pin labels*

## 4. How the sensors will connect

Each sensor talks to the ESP32 a little differently, so we have planned them one by one. Figure 3 gives the overall picture and Table 2 has the details.

![Planned sensor connections to the ESP32](images/image4.png)

*Figure 3. Planned connection diagram (preliminary; power and ground lines not drawn)*

| **Component**         | **Signal type**                            | **Planned pins**                                         | **Still to check**                        |
|-----------------------|--------------------------------------------|----------------------------------------------------------|-------------------------------------------|
| Soil moisture sensor  | Analog                                     | AO to an ADC1 pin, for example GPIO34                    | Supply voltage and output range           |
| Soil EC sensor        | Analog or digital, depending on the module | ADC1 pin if analog; the module’s own protocol if digital | Interface type, output method and voltage |
| INMP441 microphone    | Digital audio (I²S)                        | BCLK/SCK to GPIO26, WS to GPIO25, SD to GPIO33           | L/R setting from the module documentation |
| TSL2591 (if included) | Digital (I²C)                              | SDA to GPIO21, SCL to GPIO22                             | Whether it is part of the final build     |

*Table 2. Planned connections*

The GPIO numbers are starting points for a typical DevKit board. We will confirm them against our own board and the datasheets of the modules we buy, and update the diagram if anything changes.

### Electrical precautions

A wrong connection can damage the ESP32 or a sensor, so there are a few things we will check before powering anything on:

- The ESP32 works on 3.3 V logic. A module that runs on 5 V may also output 5 V, so we will check its output and use a level shifter or signal conditioning where needed.

- We will confirm the operating and input-voltage limits of our exact board.

- Modules that share a signal with the ESP32 will share a common ground where the circuit requires it.

- We will avoid pins reserved for the flash memory, pins that could interfere with booting and pins already in use, and keep input-only limitations in mind.

- The INMP441 is a digital microphone, so it goes on I²S pins and not on an analog input.

## 5. Planned physical prototype

The idea is a compact, modular unit that reflects the mangrove-root concept behind the project. The electronics stay together and protected, while each sensor sits wherever it can actually measure what it is meant to. Table 3 breaks this down.

| **Section**        | **Planned arrangement**                                                      | **Main concern**                                                        |
|--------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Controller         | ESP32, wiring and supporting electronics inside an enclosure                 | Dust, splashes, heat and accidental contact                             |
| Soil sensing       | Moisture and EC probes placed in, or used with, a representative soil sample | Installing the probes the same way each time so readings are repeatable |
| Water fluorescence | Light source, filter and light sensor aligned around a water sample          | Keeping ambient light out                                               |
| Boat-noise sensing | INMP441 positioned to pick up surrounding sound                              | Mounting and acoustic protection for the test environment               |
| Power and data     | USB at first; battery and solar may be considered later                      | Power-budget testing and stable data transfer                           |

*Table 3. Sections of the prototype*

We will not try to build all of this at once. The first version will be an open setup on the breadboard, where we can test one sensor at a time and fix problems easily. Only after the circuit and code are working will we move it into an enclosure and think about mounting it outdoors.

## 6. Next steps

1.  Get the moisture sensor, the EC sensor with its interface and the INMP441 microphone.

2.  Check each module’s datasheet, pin labels, supply voltage and output level.

3.  Finalise the wiring diagram and review it before applying power.

4.  Write the code for each sensor and test each one on its own with the ESP32.

5.  Calibrate the moisture and EC readings using reference procedures and representative samples.

6.  Record audio with the microphone and see whether it is good enough for detecting boat noise.

7.  Combine the sensors, connect the ESP32 to the dashboard and confirm that the values shown match the real readings.

8.  Assemble the enclosure and test power use, environmental protection and performance in the field.
