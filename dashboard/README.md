# Dashboard and Alerts – Nasma Al-Khayr

The Nasma Al-Khayr dashboard is a bilingual environmental monitoring interface developed using Python and Streamlit. It brings agricultural and coastal monitoring concepts together in one platform.

## Dashboard Overview

The dashboard provides:
- English and Arabic language support.
- Project overview and navigation.
- FarmGuard agricultural monitoring.
- CoastGuard coastal monitoring.
- Environmental condition indicators and alerts.
- Interactive demonstration inputs.

## FarmGuard – Agricultural Monitoring

FarmGuard focuses on soil electrical conductivity (EC) and soil moisture.

Users can adjust demonstration values to explore different soil conditions. Predefined thresholds classify the inputs and display corresponding statuses and alerts.

## CoastGuard – Coastal Monitoring

CoastGuard demonstrates a coastal monitoring concept focused on potential pollution indicators, including possible fuel contamination and coastal waste. It presents simulated indicators and demonstrates how potential alerts could be displayed.

## Alert System

The dashboard presents condition-based alerts to communicate potential environmental concerns. Alert classifications in the demonstrations are based on predefined conditions and simulated inputs, not validated live environmental measurements.

## Technology Stack

- Python
- Streamlit
- Supabase
- PostgreSQL

## Running the Dashboard

From the project root directory:

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

## Prototype Limitations

The current dashboard is a software prototype using simulated demonstration inputs. Physical sensor integration, calibrated measurements and field validation remain future development priorities.

## Live Dashboard

https://nasma-al-khayr.streamlit.app/

**Team NXTGEN | Tatweer Hackathon – Environment Track**
