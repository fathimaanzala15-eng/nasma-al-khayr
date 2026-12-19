# Nasma Al-Khayr — MVP Evidence for Judges

**Team:** NXTGEN  
**Project:** Nasma Al-Khayr (نسمة الخير)  
**Track:** Environment — Ma Hawa Environment Award  
**Target area:** Al Mirfa and the Al Dhafra region, UAE  
**Repository:** https://github.com/fathimaanzala15-eng/nasma-al-khayr  
**Live dashboard:** https://nasma-al-khayr.streamlit.app/

## 1. What the MVP demonstrates

Nasma Al-Khayr is an environmental monitoring prototype designed around two risks relevant to the Al Dhafra coastal and agricultural environment:

- **FarmGuard:** demonstrates how soil electrical conductivity (EC) and moisture readings can be used to identify potential soil salinity and moisture concerns.
- **CoastGuard:** demonstrates a proposed approach to flagging possible coastal pollution anomalies using fluorescence-related signals and boat-related acoustic activity.

The current MVP is a working, interactive software dashboard. It allows users to explore the two modules, enter demonstration values, and view the resulting status and alerts.

The dashboard includes:
- English and Arabic interface options.
- An Al Mirfa-focused dashboard and location context.
- Interactive FarmGuard inputs and threshold-based status classification.
- CoastGuard demonstration and research information.
- Alert and testing sections.
- Sustainability and technical research information.

## 2. How the system works

The current software prototype follows this flow:

```mermaid
flowchart TD
    A[User opens Nasma Al-Khayr dashboard] --> B[Select FarmGuard or CoastGuard]
    B --> C{Module}
    C -->|FarmGuard| D[Enter demonstration EC and moisture values]
    D --> E[Apply configured threshold rules]
    E --> F[Display status and alert]
    C -->|CoastGuard| G[Explore simulated coastal indicators]
    G --> H[Display demonstration information and potential anomaly status]
    F --> I[Dashboard results]
    H --> I
    I --> J[Testing and research sections]
```

### FarmGuard demonstration logic

The FarmGuard interface accepts soil EC and moisture values. The current demonstration rules classify EC values of 4 dS/m or above as elevated and values of 8 dS/m or above as high. Moisture values below 20% or above 80% are also flagged for attention.

These are prototype demonstration thresholds, not field-calibrated limits for Al Mirfa farms.

### CoastGuard demonstration logic

CoastGuard presents the proposed use of fluorescence-related signals and boat-related acoustic activity as indicators that could help identify possible coastal pollution events.

The current CoastGuard indicators are simulated. They have not been validated through field measurements.

## 3. What is real and what is simulated?

Transparency is important when evaluating this prototype.

| Component | Current status |
|---|---|
| Streamlit dashboard | Working software prototype |
| English/Arabic interface | Implemented |
| FarmGuard user inputs | Interactive |
| FarmGuard threshold classification | Implemented using demonstration rules |
| CoastGuard indicators | Simulated demonstration |
| Al Mirfa location context | Included in dashboard |
| ESP32 board | Available for planned hardware development |
| Environmental sensors connected to ESP32 | Not yet connected |
| Live soil EC/moisture measurements | Not available |
| Live coastal pollution measurements | Not available |
| Field validation in Al Dhafra | Not completed |

**Important:** The dashboard does not currently claim to detect real environmental pollution or measure live soil conditions. Demonstration values and simulated indicators are used to show the proposed system behaviour.

## 4. Hardware and physical implementation

The project includes an ESP32-based hardware development plan. The intended next step is to connect suitable environmental sensors, collect readings, and send them to the dashboard.

At the current submission stage:
- An ESP32 development board is available.
- Sensors have not been connected and calibrated for this MVP.
- No live environmental readings are being collected.

Therefore, the software dashboard is the working MVP being demonstrated. No physical sensor operation is claimed.

## 5. Technical notes and how to run the project

**Main dashboard file:** `dashboard/app.py`  
**Framework:** Python and Streamlit  
**Repository:** `fathimaanzala15-eng/nasma-al-khayr`

To run the dashboard locally:

1. Clone or download the repository.
2. Open Terminal in the repository folder.
3. Install the packages listed in the repository's `requirements.txt` file, if present.
4. Run:

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will provide a local URL in the terminal.

The deployed version is available at:

https://nasma-al-khayr.streamlit.app/

## 6. What is novel about the approach?

The project brings two environmental concerns into one location-focused prototype:

1. **Agricultural monitoring:** FarmGuard demonstrates how soil EC and moisture information could help farmers identify conditions that may require attention.
2. **Coastal monitoring:** CoastGuard explores a proposed combination of fluorescence-related and acoustic indicators for possible coastal pollution monitoring.
3. **One dashboard:** Both modules are presented through a single bilingual interface.
4. **Transparent demonstration:** The prototype separates implemented software behaviour from simulated data and future hardware work.

The novelty we are presenting is the combined, locally focused monitoring approach and its prototype implementation. We are not claiming that the individual sensing methods are new inventions.

## 7. Testing and evidence

The dashboard has been prepared for external software-prototype review. Test records should be read according to the module and activity actually tested.

Evidence to include with the submission:
- Screenshots of the working dashboard.
- Screenshots showing FarmGuard input values and resulting classifications.
- Screenshots of the CoastGuard demonstration.
- Actual tester feedback or completed test records.
- Hardware photographs only if they show a real physical setup.

Testing of the interactive software prototype should not be described as physical sensor testing.

## 8. Current limitations and future work

The main limitations are the absence of connected and calibrated sensors, the use of simulated CoastGuard indicators, and the lack of field validation in Al Dhafra.

Future development would include:
- Connecting suitable sensors to the ESP32.
- Calibrating and testing sensors under real conditions.
- Collecting and validating environmental readings.
- Testing the system with relevant farmers and environmental stakeholders.
- Improving alert thresholds using validated local data.

## 9. Project links

- **GitHub repository:** https://github.com/fathimaanzala15-eng/nasma-al-khayr
- **Live dashboard:** https://nasma-al-khayr.streamlit.app/

**Nasma Al-Khayr — a prototype for exploring connected agricultural and coastal environmental monitoring in Al Dhafra.**
