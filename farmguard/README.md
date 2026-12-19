# FarmGuard – Agricultural Monitoring Module

## 1. Introduction

FarmGuard is the agricultural monitoring component of Nasma Al-Khayr. It focuses on soil salinity and moisture conditions affecting agricultural land, particularly in coastal farming environments.

Soil salinity can affect water availability and plant growth. Monitoring soil electrical conductivity (EC) and moisture can help identify conditions that may require further investigation.

## 2. Objectives

- Demonstrate soil salinity monitoring using electrical conductivity indicators.
- Monitor soil moisture conditions.
- Display illustrative soil-condition readings.
- Generate conditional alerts when simulated readings reach defined thresholds.
- Demonstrate how future sensor integration could support agricultural monitoring.

## 3. Parameters Monitored

| Parameter | Purpose |
|---|---|
| Electrical conductivity (EC) | Indicates the level of dissolved salts in a soil or water sample |
| Soil moisture | Indicates the moisture condition of the soil |

The dashboard uses illustrative EC and moisture inputs for demonstration.

## 4. Software Implementation

The FarmGuard dashboard provides interactive inputs that allow users to change simulated EC and moisture values.

The prototype demonstrates:

- Normal soil-condition scenarios.
- Elevated salinity scenarios.
- Low and high moisture scenarios.
- Conditional alert generation.
- Illustrative responses to different input conditions.

The dashboard uses approximately 4 dS/m as an illustrative EC alert trigger. This is a demonstration threshold, not a universal agricultural threshold or a calibrated crop-specific recommendation.

## 5. Proposed Hardware

The proposed physical implementation uses:

- ESP32 development board.
- Soil electrical conductivity sensor.
- Soil moisture sensor.
- Suitable power supply.
- Connecting wires and prototyping components.

The available ESP32 board, breadboard and jumper wires provide a starting point for hardware development. The environmental sensors have not yet been integrated into the prototype.

## 6. Proposed Working Principle

1. Soil sensors would collect EC and moisture readings.
2. The ESP32 would receive the sensor outputs.
3. The readings would be processed and transmitted to the monitoring application through a suitable communication method.
4. The dashboard would display the readings.
5. Conditional alerts could indicate soil conditions requiring further assessment.

This describes the proposed implementation, not a completed physical sensing workflow.

## 7. Limitations

- Current readings are simulated.
- No actual soil EC sensor calibration has been completed.
- No field measurements have been collected through FarmGuard.
- The prototype does not independently diagnose crop damage or determine irrigation requirements.

## 8. Future Development

- Integrate physical EC and moisture sensors.
- Calibrate readings against reference instruments.
- Test in representative agricultural soil.
- Evaluate different soil and crop conditions.
- Investigate safe, controlled irrigation integration.

**Module:** FarmGuard  
**Project:** Nasma Al-Khayr  
**Team:** NXTGEN
