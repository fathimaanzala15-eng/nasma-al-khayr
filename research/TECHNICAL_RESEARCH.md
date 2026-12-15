# C. Technical Research
## Nasma Al-Khayr — Environmental Monitoring Prototype

**Competition track:** Environment — Protecting Al Dhafra's Water and Nature  
**Document:** Technical research for the prototype  
**Status:** Design-stage research; hardware firmware and field validation are not yet complete.

---

## 1. Introduction

Nasma Al-Khayr is a proposed environmental monitoring system intended to help identify potential environmental changes around coastal and agricultural areas in Al Dhafra. The project concept combines water fluorescence monitoring, soil moisture and salinity observations, boat-noise monitoring, and a dashboard for displaying readings and alerts.

This report examines the technical foundation of the ESP32 controller, capacitive soil-moisture sensing, electrical conductivity (EC) measurement, sensor calibration, and data transmission to the dashboard. It is based on the project's component checklist and the *Nasma Al-Khayr Project Guide, Red-Team and Demo Plan*.

**Important implementation distinction:** the current component checklist includes a handheld EC meter, not an EC probe/module connected to the ESP32. Therefore, EC measurement is currently a manual measurement in the planned setup unless the hardware design is later changed. The report does not claim that EC readings are already transmitted automatically.

## 2. ESP32 Capabilities and Limitations

### 2.1 Overview

The planned controller is an **ESP32 DevKit V1 or compatible ESP32 development board**. The ESP32 is a microcontroller platform designed for embedded and Internet of Things (IoT) applications. It can read sensor signals, perform basic processing, control outputs, and communicate with other devices.

The ESP32 is suitable for this prototype because it combines processing, input/output interfaces, and wireless communication on one relatively compact development board.

### 2.2 Relevant capabilities

- **Processing:** The ESP32 can execute the firmware that reads sensors, filters or checks measurements, applies threshold rules, and prepares data for transmission.
- **Wi-Fi:** Built-in Wi-Fi can be used to send readings to a local network or an internet-connected service, provided a suitable network and receiving endpoint are available.
- **Bluetooth:** Bluetooth can support short-range communication or configuration where required. It is not necessary for the initial USB-connected dashboard demonstration.
- **GPIO:** General-purpose input/output pins allow the board to connect to digital sensors and control devices such as indicator LEDs or a valve driver.
- **ADC:** Analog-to-digital converter inputs can read analog voltage outputs from compatible sensors, such as many capacitive soil-moisture modules. The sensor output must remain within the board's permitted input range.
- **I²C and UART:** These interfaces allow communication with digital sensors and serial devices. The TSL2591 light sensor uses I²C.
- **Low-power modes:** ESP32 power-management features can reduce energy use when the device spends time sleeping between measurements. Actual battery life must be measured with the final hardware and sampling schedule.

### 2.3 Limitations and design considerations

1. **ADC accuracy:** An ADC reading is not automatically a precise physical measurement. ADC variation, noise, attenuation settings, wiring, power supply quality, and differences between boards can affect readings. Calibration is required when converting analog voltage into a meaningful moisture estimate.
2. **Input voltage:** ESP32 GPIO is designed for low-voltage logic. Sensor outputs must not exceed the electrical limits of the selected board. A voltage divider or signal-conditioning circuit may be required for incompatible sensors.
3. **Pin availability:** Some GPIO pins have boot-strapping or input-only restrictions. The final pinout must be checked against the exact DevKit board before wiring.
4. **Wireless dependency:** Wi-Fi transmission depends on network availability, signal strength, and a configured receiving service. A disconnected network can interrupt live dashboard updates.
5. **Power consumption:** Wi-Fi transmission and active sensing consume energy. A battery-powered field unit needs a measured power budget, not an assumed runtime.
6. **Environmental protection:** A development board is not automatically waterproof or corrosion-proof. Outdoor deployment requires a suitable enclosure, cable protection, and protection against moisture, heat, dust, and salt exposure.
7. **Not a substitute for laboratory instruments:** The ESP32 processes sensor outputs; it does not itself provide laboratory-grade measurement accuracy.

### 2.4 Role in Nasma Al-Khayr

The ESP32 is intended to act as the local controller. It can acquire the capacitive moisture sensor's output and the TSL2591's digital light readings, process the available values, and send supported measurements to the dashboard. It may also control prototype indicators or other outputs once the firmware and circuit are implemented.

The project's guide describes an example serial data line at 115200 baud. This is a proposed interface format for the dashboard connection, not evidence that the firmware is already complete.

## 3. Capacitive Soil Moisture Sensing

### 3.1 Working principle

A capacitive soil-moisture sensor estimates the water content of soil by detecting changes in the electrical capacitance of the sensor-and-soil system. The soil surrounding the probe acts as part of the dielectric material. Water has a much higher dielectric permittivity than dry soil minerals and air, so a change in water content changes the effective dielectric properties around the sensor.

The sensor's electronic circuit converts this change into an electrical output, commonly an analog voltage. The ESP32 can sample that voltage through an appropriate ADC input. A calibration relationship is then used to estimate moisture.

### 3.2 Why a capacitive sensor is selected

Compared with a basic resistive probe that measures conduction between exposed electrodes, a capacitive sensor does not need to rely on direct DC current passing through the soil. This can reduce electrode corrosion associated with continuously exposed resistive probes. It is therefore a practical choice for a low-cost prototype intended for repeated soil observations.

This does not mean that a capacitive sensor is immune to environmental effects or maintenance. Probe condition, installation, soil composition, and salinity can still influence the output.

### 3.3 Role in Nasma Al-Khayr

The sensor provides an indication of moisture conditions in the date-farm soil zone. Moisture information is important when interpreting salinity: soil EC can change with water content, so moisture and salinity should not be treated as unrelated measurements.

The moisture reading can help the system assess whether soil is relatively dry or wet and provide context for any irrigation or leaching decision. The sensor alone does not measure salt concentration.

### 3.4 Limitations

- Soil texture, density, compaction, mineral composition, and air gaps around the probe can affect the reading.
- Salinity and temperature can influence dielectric measurements and the sensor's output.
- A calibration developed for one soil may not produce accurate moisture percentages in another soil.
- Low-cost sensors generally provide a relative or estimated moisture value unless validated against a reference method.
- Placement depth and position must remain consistent when comparing readings over time.

For Al Dhafra, sandy soils and saline conditions make site-specific testing particularly important.

## 4. Electrical Conductivity Measurement

### 4.1 What electrical conductivity indicates

Electrical conductivity (EC) describes how readily an aqueous solution conducts electrical current. Dissolved ions, including salts, carry electrical charge through the solution. In general, a higher concentration of dissolved ions produces a higher EC reading.

EC is commonly reported in microsiemens per centimetre (µS/cm), millisiemens per centimetre (mS/cm), or decisiemens per metre (dS/m). The units are related:

**1 mS/cm = 1 dS/m = 1000 µS/cm.**

EC is an indicator of the total ionic conductivity of a sample. It does not identify which salts or individual ions are present.

### 4.2 Relevance to soil salinity

Salinity is an important concern for agricultural soils because excess dissolved salts can make it harder for plants to take up water. Monitoring EC can therefore help identify changes associated with salt accumulation.

A key distinction is that different soil EC methods produce different kinds of results:

- **EC of a soil-water extract:** EC is measured after mixing soil with water at a defined ratio, such as 1:1, 1:2, or 1:5.
- **ECe:** EC of the extract from a saturated soil paste. This is a widely used reference measure for assessing soil salinity and crop salt tolerance.
- **Bulk/apparent soil EC:** A field sensor measures the combined influence of soil properties, moisture, and salts. It is not automatically equal to ECe.

Results from different extraction ratios or measurement methods must not be compared as if they were the same measurement. A site-specific relationship may be needed to estimate ECe from a field sensor.

### 4.3 Planned EC measurement in this prototype

The supplied component checklist specifies a **handheld EC meter and suitable calibration solution**. This meter can be used to measure the conductivity of a prepared sample or a solution according to the meter's instructions.

Because it is handheld and is not listed as an ESP32-connected sensor module, the current plan should treat EC readings as manually collected measurements. An operator can record the value and enter it into the dashboard or project dataset if the dashboard supports manual input.

The project guide also discusses a future soil EC probe and an automated salinity-monitoring concept. That is a possible later development, but it should not be described as part of the current hardware unless an appropriate probe, interface circuit, and firmware are added.

### 4.4 Limitations and interpretation

- EC measures overall ionic conductivity; it does not identify specific salts or determine sodium concentration by itself.
- Temperature affects conductivity. Readings should be temperature-compensated or reported at a defined reference temperature, commonly 25 °C.
- Soil moisture affects bulk EC, so readings taken at different moisture conditions may not be directly comparable.
- Soil texture and extraction procedure affect soil EC results.
- A handheld meter's reading from an extract is not automatically the same as in-situ bulk soil EC or ECe.

The project guide mentions approximately **4 dS/m ECe** as a date-palm-related reference threshold. This value must be interpreted specifically as an ECe-based reference, not applied directly to an uncalibrated handheld reading from an arbitrary soil-water mixture. Local soil conditions, cultivar, water quality, and the chosen test method should be considered before using any threshold to trigger irrigation.

## 5. Sensor Calibration and Accuracy

### 5.1 Why calibration is necessary

Calibration establishes the relationship between a sensor's output and a known reference value. Without calibration, a sensor may produce repeatable numbers that do not accurately represent the physical quantity being measured.

Calibration is especially important for this project because the prototype is intended for a region where soil texture, moisture, and salinity may vary.

### 5.2 Capacitive moisture sensor calibration

A practical initial calibration procedure is:

1. Record the sensor's raw output in air or in a consistently prepared dry-soil condition. This provides a low-moisture reference for the chosen setup.
2. Record the output in the same soil after adding a measured quantity of water and allowing it to distribute evenly.
3. Prepare several moisture levels rather than relying only on two points if a more reliable moisture estimate is required.
4. For stronger validation, determine actual soil water content gravimetrically: weigh a soil sample, dry it using an appropriate laboratory procedure, and compare wet and dry mass.
5. Repeat measurements and create a calibration curve relating raw sensor output to the reference moisture content.
6. Repeat or verify the calibration for the soil type and installation conditions where the sensor will be used.

The raw output may increase or decrease as moisture rises depending on the sensor circuit. The direction must be established experimentally; it should not be assumed.

### 5.3 EC meter calibration

The handheld EC meter should be calibrated using a conductivity standard solution that is suitable for its measurement range and the manufacturer's procedure.

A commonly used conductivity standard is **1.413 mS/cm (1413 µS/cm) at 25 °C**. If the meter and application support multi-point calibration, standards spanning the expected measurement range can improve confidence across that range.

Recommended procedure:

1. Check the meter's manual for its supported standards and calibration steps.
2. Use fresh, uncontaminated calibration solution and note its stated value and reference temperature.
3. Rinse the probe with deionized or distilled water before calibration, then gently remove excess droplets without contaminating the standard.
4. Immerse the probe to the required depth, remove trapped air bubbles, and wait for the reading to stabilize.
5. Calibrate according to the meter's instructions.
6. Rinse the probe between samples and standards.
7. Record the standard value, temperature, calibration date, and meter reading.

The project guide recommends three standard solutions for a future continuous soil-EC measurement arrangement. The exact standards must be selected to match the range and calibration capability of the actual instrument.

### 5.4 Accuracy and sources of error

| Source of error | Possible effect | Control measure |
|---|---|---|
| Different soil textures | Moisture sensor output changes for the same water content | Calibrate using representative local soil |
| Salinity | Can influence dielectric moisture readings and EC | Record moisture and EC together; validate in saline soil |
| Temperature | Changes conductivity and can affect sensor response | Use temperature compensation where available |
| Inconsistent probe depth | Produces readings from different soil zones | Mark and maintain installation depth |
| Poor electrical connections | Causes unstable or noisy readings | Check wiring and connections; secure cables |
| Sensor contamination or damage | Causes drift or unreliable output | Inspect and clean according to manufacturer guidance |
| ADC variation and electrical noise | Changes ESP32 analog readings | Use suitable ADC settings, stable power, repeated samples and calibration |
| Incorrect sample preparation | Makes EC results incomparable | Use a consistent soil-to-water ratio or a defined saturated-paste method |

### 5.5 Accuracy validation plan

The prototype should not claim a numerical accuracy percentage until it has been tested. A basic validation plan is:

- Take repeated readings from the same sample to assess repeatability.
- Compare moisture estimates with a reference moisture measurement.
- Compare EC meter readings against the calibration standard before testing samples.
- Record sample temperature, soil type, sample preparation method, and measurement units.
- Test more than one soil condition representative of the intended site.
- Report observed differences and limitations rather than assuming the sensor's advertised accuracy will be achieved in the field.

## 6. Data Transmission to the Dashboard

### 6.1 Proposed data flow

The intended data path is:

**Sensor → ESP32 → data formatting → communication link → dashboard → display and alert logic**

1. **Data acquisition:** The ESP32 reads the capacitive moisture sensor through an analog input and reads the TSL2591 through its I²C interface.
2. **Processing:** Firmware checks the readings, applies calibration values, and prepares the values for display. Invalid or missing readings should be identified rather than silently treated as real measurements.
3. **Formatting:** The ESP32 can package the values in a compact JSON object. JSON makes it easier for dashboard software to identify each measurement by its field name.
4. **Transmission:** For the first hardware demonstration, the project guide proposes a USB serial connection between the ESP32 and a computer. The ESP32 sends one JSON line per reading at **115200 baud**.
5. **Dashboard display:** The dashboard reads the incoming data and updates the relevant gauges, status indicators, and alert feed.

### 6.2 Example data format

The project guide provides the following example serial message:

```json
{"uv":42,"ec":3.1,"moist":30,"boat":0,"valve":0}
```

The field names represent example dashboard values:

- `uv`: fluorescence/light-sensor measurement or processed indicator. The exact meaning and scale must be defined in firmware.
- `ec`: electrical conductivity value. In the current component plan, this would need to be entered manually unless an ESP32-connected EC sensor is added.
- `moist`: calibrated soil-moisture value or percentage. The unit and calibration must be defined.
- `boat`: boat-noise status indicator. This requires the relevant acoustic hardware and firmware.
- `valve`: valve status indicator. This requires a valve output and driver circuit.

The values above are illustrative examples from the project guide, not verified live sensor readings.

### 6.3 Communication options

**USB serial (initial prototype):** This is the simplest planned connection for a computer-based demonstration. It avoids the need for Wi-Fi during the first hardware test. The dashboard must be able to access the selected serial port, and the browser or application must support the required serial interface.

**Wi-Fi (possible later version):** The ESP32 can transmit data over Wi-Fi to a local server or cloud endpoint. HTTP requests or MQTT messaging are possible approaches, but they require a receiving service, network configuration, and suitable security measures. These are options for future implementation, not confirmed features of the current prototype.

**Long-range radio (deployment concept):** The project guide describes long-range radio from a field node to a gateway, followed by delivery to the dashboard and phone alerts. This requires additional radio hardware and a gateway. It is not achieved by the ESP32's built-in Wi-Fi alone and should be treated as a deployment-stage design.

### 6.4 Reliability and security considerations

- Include a timestamp or sequence number so the dashboard can identify when a reading was taken.
- Define units and calibration status for each measurement.
- Detect missing, malformed, or out-of-range data.
- Buffer readings locally if the network is temporarily unavailable, if storage is added.
- Avoid sending passwords or network credentials in plain text.
- Use authenticated and encrypted communication for any internet-connected deployment.
- Show stale-data or disconnected status on the dashboard rather than displaying old readings as if they were current.

### 6.5 Current implementation status

According to the project guide, the dashboard has a simulator and a proposed **Connect ESP32** workflow, but the firmware and exact pinout have not yet been written. The dashboard simulator uses demonstration data. Live sensor transmission should therefore be described as planned until it has been implemented and tested with the physical ESP32.

## 7. Technical Summary

| Component / function | Planned role | Important limitation |
|---|---|---|
| ESP32 DevKit V1 | Main controller and communication interface | Needs correct wiring, firmware, power management and environmental protection |
| Capacitive moisture sensor | Estimates soil moisture | Requires soil-specific calibration; salinity and texture affect readings |
| TSL2591 | Measures visible and infrared light from the fluorescence setup | It is not a UV sensor; optical arrangement and filtering require testing |
| 365 nm UV-A torch | Excites fluorescence in the water sample | Requires safe handling and controlled measurement conditions |
| 450 nm long-pass filter | Filters shorter-wavelength light in the optical arrangement | Filter performance and sensor response must be validated together |
| Handheld EC meter | Manual EC measurement of prepared samples | Not automatically connected to the ESP32 in the current component list |
| Dashboard | Displays readings, status and alerts | Live hardware integration remains to be implemented and tested |

## 8. Conclusion

The ESP32 provides a practical controller for the Nasma Al-Khayr prototype because it can interface with sensors, process measurements, and support both serial and wireless communication. The capacitive moisture sensor can provide useful information about soil-water conditions, while EC measurement can help assess dissolved-salt levels when the sample preparation method and measurement units are clearly defined.

Reliable results depend on calibration and validation under representative local soil conditions. Moisture readings should not be treated as universally accurate percentages, and EC readings from different methods should not be compared without accounting for the extraction method, temperature, and soil moisture.

For the current component plan, the handheld EC meter is a manual instrument. Automatic EC transmission would require a compatible EC sensing module, suitable signal conditioning, and additional firmware. Likewise, the project's dashboard simulator should be distinguished from a working live-data connection. These limitations are important to document transparently as the prototype develops.

---

## References

1. Espressif Systems. **ESP32 Series — Documentation and Technical Resources.** https://www.espressif.com/en/products/socs/esp32/documentation
2. Espressif Systems. **ESP32 Datasheet.** https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
3. Espressif Systems. **Arduino-ESP32 Serial (UART) Documentation.** https://docs.espressif.com/projects/arduino-esp32/en/latest/libraries/serial.html
4. ams OSRAM. **TSL2591 Ambient Light Sensor.** https://ams-osram.com/products/sensor-solutions/ambient-light-color-spectral-proximity-sensors/ams-tsl25911-ambient-light-sensor
5. Virginia Cooperative Extension. **Soil Moisture Sensors for Agricultural Irrigation: An Overview on Sensor Types.** https://spes.vt.edu/content/pubs_ext_vt_edu/en/BSE/BSE-338/BSE-338.html
6. Nagahage, E. A. A. D., Nagahage, I. S. P., and Fujino, T. (2019). **Calibration and Validation of a Low-Cost Capacitive Moisture Sensor to Integrate the Automated Soil Moisture Monitoring System.** *Agriculture*, 9(7), 141. https://doi.org/10.3390/agriculture9070141
7. USDA Agricultural Research Service. **Methods of Soil Analysis: Electrical Conductance of Soil Extracts.** https://www.ars.usda.gov/arsuserfiles/20360500/pdf_pubs/P2558.pdf
8. USDA Natural Resources Conservation Service. **Soil Health — Electrical Conductivity.** https://www.nrcs.usda.gov/sites/default/files/2022-10/Soil%20Electrical%20Conductivity%20Educators.pdf
9. Food and Agriculture Organization of the United Nations (FAO). **Guidelines for Brackish Water Use for Agricultural Production in the NENA Region.** https://icid-ciid.org/icid_data_web/FAO-Guidelines-for-brackish-water-use-2023.pdf
10. Mettler Toledo. **Conductivity Meters — Calibration and Measurement Guidance.** https://www.mt.com/gb/en/home/products/Laboratory_Analytics_Browse/pH-meter/pH-meters/conductivity-meter.html

**Project source:** *Nasma Al-Khayr (نسمة الخير): Project Guide, Red-Team and Demo Plan*, prepared December 2, 2026, especially Sections 3, 4, 6, 7 and 10.
