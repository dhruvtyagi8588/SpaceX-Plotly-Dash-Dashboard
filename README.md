
# SpaceX Falcon 9 – Interactive Plotly Dash Dashboard

## Project Overview

This project is part of the IBM Applied Data Science Capstone course. It provides an interactive dashboard for analyzing historical SpaceX Falcon 9 first-stage landing outcomes using Python, Pandas, Plotly and Dash.

## Project Objectives

- Analyze successful landing outcomes across launch sites.
- Compare success and failure rates.
- Explore the relationship between payload mass and landing outcomes.
- Analyze landing outcomes across different booster versions.
- Enable interactive data exploration.

## Technologies Used

- Python
- Pandas
- Plotly Express
- Plotly Dash
- IBM Skills Network Cloud IDE
- GitHub

## Dashboard Features

1. Interactive launch site selection dropdown.
2. Dynamic success pie chart.
3. Payload mass range slider from 0 to 10,000 kg.
4. Interactive scatter plot with booster version categories.
5. Site-specific success and failure analysis.

## Key Findings

### Share of Successful Outcomes by Launch Site

| Launch Site | Share of Successes |
|---|---:|
| KSC LC-39A | 41.7% |
| CCAFS LC-40 | 29.2% |
| VAFB SLC-4E | 16.7% |
| CCAFS SLC-40 | 12.5% |

KSC LC-39A contributed the largest share of successful outcomes in the dashboard dataset.

### KSC LC-39A Landing Outcomes

- Success rate: 76.9%
- Failure rate: 23.1%

The payload scatter plot demonstrates that both successful and unsuccessful outcomes occur across different payload ranges and booster versions.

## Dashboard Screenshots

### 1. Successful Outcomes Across All Launch Sites

![All Launch Sites](Dashboard_01_All_Sites.png)

### 2. KSC LC-39A Success and Failure Rates

![KSC LC-39A](Dashboard_02_KSC_LC39A.png)

### 3. Payload Mass vs. Landing Outcome

![Payload Analysis](Dashboard_03_Payload_All_Sites.png)

### 4. Filtered Payload Range: 2,000–5,000 kg

![Filtered Payload](Dashboard_04_Filtered_Payload.png)

## Repository Contents

| File | Description |
|---|---|
| spacex_dash_app.py | Interactive dashboard application |
| spacex_launch_dash.csv | IBM Skills Network dashboard dataset |
| Dashboard_01_All_Sites.png | Overall success distribution |
| Dashboard_02_KSC_LC39A.png | Site-specific landing outcomes |
| Dashboard_03_Payload_All_Sites.png | Overall payload analysis |
| Dashboard_04_Filtered_Payload.png | Filtered payload analysis |

## How to Run the Application

Install the required libraries:

```bash
pip install pandas dash plotly
```

Run the Python application:

```bash
python spacex_dash_app.py
```

Open the dashboard in your browser:

http://localhost:8050

## Data Source

IBM Skills Network – SpaceX Launch Dashboard Dataset.

The results represent the historical course dataset and
should not be interpreted as current SpaceX performance.

## Conclusion

The interactive dashboard enables users to explore Falcon 9
landing outcomes based on launch site, payload mass and
booster version. It provides a visual understanding of
historical landing performance and supports further
exploratory and predictive analysis.

## Author

Dhruv Tyagi

IBM Applied Data Science Capstone Project
