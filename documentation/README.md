# Nasma Al-Khayr – Technical Documentation

## 1. Project Overview

Nasma Al-Khayr (نسمة الخير), developed by Team NXTGEN, is an environmental monitoring prototype designed around agricultural and coastal environmental challenges in the Al Dhafra region of Abu Dhabi, UAE.

The project focuses on two connected environmental monitoring areas:

- Agricultural soil salinity and moisture monitoring through FarmGuard.
- Coastal environmental anomaly monitoring through CoastGuard.

The objective is to demonstrate how environmental indicators, software-based monitoring and alert systems could support early awareness and decision-making.

## 2. System Architecture

The proposed system consists of the following components:

1. **Monitoring modules:** FarmGuard and CoastGuard represent the agricultural and coastal monitoring functions.
2. **ESP32 hardware:** Proposed microcontroller for future sensor integration.
3. **Dashboard:** A Streamlit application presenting environmental indicators, simulations and alerts.
4. **Database:** Supabase is used to support the dashboard's alert data.
5. **User interface:** English and Arabic language support.

The current software prototype uses simulated environmental inputs to demonstrate the proposed monitoring workflows.

## 3. Software Technologies

| Technology | Purpose |
|---|---|
| Python | Main application programming language |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation and map presentation |
| Supabase | Alert data storage and retrieval |
| ESP32 | Proposed hardware controller |
| GitHub | Source code and project documentation |

## 4. Monitoring Modules

### FarmGuard
Focuses on soil electrical conductivity (EC) and moisture indicators to demonstrate agricultural soil-condition monitoring.

### CoastGuard
Focuses on simulated fluorescence anomalies and acoustic activity indicators to demonstrate coastal monitoring scenarios.

Detailed module documentation is maintained in the respective FarmGuard and CoastGuard folders.

## 5. Hardware Development Status

The team has an ESP32 development board, a breadboard and jumper wires available for prototyping.

The environmental sensors required for actual measurements have not yet been integrated. Sensor selection, circuit implementation, calibration and physical validation remain future development tasks.

## 6. Data and Validation

The dashboard contains illustrative and simulated values. These are used to demonstrate the proposed system's behaviour and should not be interpreted as verified environmental measurements.

The software prototype was reviewed by external testers through module-based testing activities. This feedback evaluates the software experience, not the accuracy of physical environmental sensors.

## 7. Limitations

- No completed field deployment.
- No validated real-time environmental sensor measurements.
- No completed physical soil salinity or coastal pollution detection.
- Simulated fluorescence and acoustic indicators require real-world validation.
- Proposed hardware requires further implementation and calibration.

## 8. Future Development

- Integrate appropriate environmental sensors with the ESP32.
- Calibrate sensors against reference measurements.
- Conduct agricultural and coastal field testing.
- Improve alert validation and reliability.
- Evaluate long-term power requirements and solar-powered operation.
- Work with relevant environmental stakeholders.

---

**Project:** Nasma Al-Khayr (نسمة الخير)  
**Team:** NXTGEN  
**Track:** Environment – Al Dhafra  
**Hackathon:** Tatweer Hackathon Edition 2
