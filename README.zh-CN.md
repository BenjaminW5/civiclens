<div align="center">

![CivicLens — 社会透镜](docs/images/banner.svg)

**从人口结构到教育与经济，用图表观察社会。**

[English](README.md) · [简体中文](README.zh-CN.md)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-16324F?style=flat-square&logo=flask&logoColor=white)
![ECharts](https://img.shields.io/badge/ECharts-Interactive_Charts-AA344D?style=flat-square)
![Bootstrap](https://img.shields.io/badge/Bootstrap-UI-7952B3?style=flat-square&logo=bootstrap&logoColor=white)

</div>

---

CivicLens 是基于大学数据可视化课程项目整理的个人作品集版本。项目通过 Flask 提供网页入口，使用 ECharts 将人口结构、教育分布和经济生活等主题组织成三个交互式看板。

名称由 **Civic（社会与公共生活）** 和 **Lens（观察数据的透镜）** 组成，中文名为 **社会透镜**。

## 功能概览

| 模块 | 展示内容 |
| --- | --- |
| 人口 | 美国各州人口地图、性别比例、种族分布、本地与外籍人口比例 |
| 教育 | 专业分布、年龄与学历结构、学校财政、学历与种族关系热力图 |
| 经济 | 通勤方式、职业分布、收入类别、学校财政收支 |

图表包含地图、柱状图、饼图、雷达图、散点图、折线图和热力图；部分图表配置了悬浮提示与图例交互。应用界面以中文为主，项目文档提供中英文两个版本。

## 界面预览

以下均为项目实际运行截图，保留原看板布局和图表内容。

### 01 · 人口 / Population

从美国各州人口地图切入，结合性别、种族与出生地分布观察人口结构。

![人口看板：地图与人口结构图表](docs/images/population.jpg)

### 02 · 教育 / Education

用环形图、雷达图和财政趋势图展示专业结构、年龄分布与教育投入。

![教育看板：专业、年龄分布与学校财政](docs/images/education.jpg)

### 03 · 经济 / Economy

围绕通勤、职业与学校财政收支，组织不同类型的经济生活数据。

![经济看板：通勤与财政图表](docs/images/economy.jpg)

## 本地运行

建议使用 Python 3.10 或更新版本。运行不需要数据库、API 密钥或 Node.js 构建流程。

```bash
git clone https://github.com/BenjaminW5/civiclens.git
cd civiclens
python -m venv .venv
```

Windows PowerShell 激活虚拟环境：

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux 激活虚拟环境：

```bash
source .venv/bin/activate
```

安装依赖并启动：

```bash
python -m pip install -r requirements.txt
python app.py
```

浏览器访问 [http://127.0.0.1:5000](http://127.0.0.1:5000)。Flask 自带服务器用于本地演示。

| 路径 | 页面 |
| --- | --- |
| `/` | 项目首页 |
| `/index` | 人口看板 |
| `/tables-data` | 教育看板 |
| `/charts-echarts` | 经济看板 |

## 技术实现

Flask 渲染 Jinja HTML 模板，ECharts 根据模板中预先写入的数据和配置绘制图表。美国地图读取本地 GeoJSON 文件。`data/` 中保留了原始材料附带的 CSV 表格，便于查看数据；修改 CSV **不会自动更新页面图表**。

```text
civiclens/
├── app.py               # Flask 页面路由
├── requirements.txt     # Python 依赖
├── templates/           # 看板与原有图表导出页面
├── static/              # 脚本、样式、地图及第三方资源
├── data/                # 参考 CSV 表格
├── README.md            # 英文说明
├── README.zh-CN.md      # 中文说明
└── ATTRIBUTION.md       # 项目来源与第三方说明
```

## 数据说明与功能边界

课程材料中包含 **2014 年美国社区调查（American Community Survey）** 的相关资料。部分页面摘要和学校财政序列可能采用其他年份。本项目适合作为历史数据可视化演示，不应视为实时统计查询服务。

