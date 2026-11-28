<div align="center">

![CivicLens — 社会透镜](docs/images/banner.svg)

**Explore the patterns behind population, education, and economic life.**

[English](README.md) · [简体中文](README.zh-CN.md)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-16324F?style=flat-square&logo=flask&logoColor=white)
![ECharts](https://img.shields.io/badge/ECharts-Interactive_Charts-AA344D?style=flat-square)
![Bootstrap](https://img.shields.io/badge/Bootstrap-UI-7952B3?style=flat-square&logo=bootstrap&logoColor=white)

</div>

---

CivicLens is a personal portfolio edition of a university data-visualization project. It brings demographic, education, and economic charts into a lightweight Flask application, using ECharts to make patterns easier to explore.

The name combines **Civic** (society and public life) with **Lens** (a way to see and understand data). Its Chinese name is **社会透镜**.

## Explore the dashboards

| View | What it presents |
| --- | --- |
| Population | US state population map, sex distribution, race distribution, and native/foreign-born population |
| Education | Degree fields, age and education distributions, school finances, and an education–race heatmap |
| Economy | Commuting, occupations, income categories, and school finance charts |

Charts include maps, bars, pies, radar charts, scatter plots, lines, and heatmaps. Tooltips and legends are configured in individual charts. The interface is primarily Chinese; the documentation is bilingual.

## A tour of the interface

Actual screenshots from the running application, preserving the original dashboard layouts and charts.

### 01 · Population

Start with the US state population map, then explore sex, race, and birthplace distributions.

![Population dashboard with a US map and demographic charts](docs/images/population.jpg)

### 02 · Education

Donut, radar, and trend charts bring together fields of study, age distributions, and school finances.

![Education dashboard with age, degree-field and finance charts](docs/images/education.jpg)

### 03 · Economy

Compare commuting, occupations, and school finance measures across the original visualization panels.

![Economy dashboard with commuting and school finance charts](docs/images/economy.jpg)

## Run locally

Use Python 3.10 or newer. No database, API key, or Node.js build is required.

```bash
git clone https://github.com/BenjaminW5/civiclens.git
cd civiclens
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

Then install and start:

```bash
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). The built-in Flask server is intended for local demonstration.

| Route | Page |
| --- | --- |
| `/` | Landing page |
| `/index` | Population |
| `/tables-data` | Education |
| `/charts-echarts` | Economy |

## How it works

Flask renders Jinja HTML templates. Chart configurations and plotted values are embedded in the templates; JavaScript renders them with ECharts. The US map loads a local GeoJSON file. The `data/` directory preserves the supplied CSV tables for reference; changing these files does **not** automatically update the charts.

```text
civiclens/
├── app.py               # Flask routes
├── requirements.txt     # Python dependency
├── templates/           # Dashboards and original chart exports
├── static/              # JavaScript, styles, map data, and vendor assets
├── data/                # Reference CSV tables
├── README.md
├── README.zh-CN.md
└── ATTRIBUTION.md
```

## Data and limitations

The supplied coursework materials reference the **2014 American Community Survey**. Some dashboard summaries and school-finance series may use other periods. Treat the application as a historical visualization demonstration, rather than a current statistical reference.

There is no live data feed, automatic ETL pipeline, database integration, user authentication, or implemented global filtering. Template controls do not necessarily represent working analytical filters. 

