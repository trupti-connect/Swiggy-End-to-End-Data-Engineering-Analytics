 <div align="center">

# 🍔 Swiggy End-to-End Data Engineering & Analytics

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&duration=3000&pause=800&color=FC8019&center=true&vCenter=true&width=850&lines=End-to-End+Data+Engineering+%F0%9F%9A%80;Microsoft+Fabric+%7C+Lakehouse+%7C+Warehouse;Automated+ETL+%26+Pipeline+Orchestration;Power+BI+%7C+SQL+%7C+AI-Powered+Analytics" alt="Typing Animation"/>

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/trupti-connect/Swiggy-End-to-End-Data-Engineering-Analytics)
[![Microsoft Fabric](https://img.shields.io/badge/Microsoft-Fabric-742774?style=for-the-badge&logo=microsoft)](https://www.microsoft.com/en-us/microsoft-fabric)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-Analytics-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.microsoft.com/en-us/sql-server)

<br/>

**Building a Modern Data Engineering Pipeline to Transform Food Delivery Data into Actionable Business Insights.**

<br/>

</div>

---

## 📌 About the Project

This project demonstrates an end-to-end data engineering and analytics solution using **Microsoft Fabric, SQL, Power BI, Python, and Generative AI**.

The solution focuses on ingesting Swiggy datasets into a Fabric Lakehouse, transferring data into a Data Warehouse, automating data cleaning through stored procedures, and building interactive dashboards for business analysis.

It also includes an AI-powered Swiggy Data Agent that uses natural language questions to generate SQL queries, execute analytical workloads, visualize results, and provide AI-generated explanations.

### ✨ Project Highlights

- Microsoft Fabric Lakehouse implementation
- Automated ETL using Fabric Data Pipelines
- Lakehouse-to-Data Warehouse integration
- SQL stored procedures for duplicate removal
- Master pipeline orchestration
- Star-schema analytical data model
- Interactive Power BI dashboards
- AI-powered natural language data analysis
- Dynamic SQL generation and visualization

---

## 🏗️ End-to-End Architecture

<div align="center">

```mermaid
flowchart TD
    A["📂 Source CSV Datasets"] --> B["🏠 Microsoft Fabric Lakehouse"]
    B --> C["📥 PL_Injection"]
    C --> D["🏢 Fabric Data Warehouse"]
    D --> E["🧹 PL_Cleanup"]
    E --> F["⚙️ SQL Stored Procedures"]
    F --> G["🧠 Analytical Data Model"]
    G --> H["📊 Power BI Dashboard"]
    G --> I["🤖 AI Swiggy Data Agent"]

    J["🚀 PL_Orchestration"] --> C
    J --> E

    style A fill:#fff0e6,stroke:#fc8019,color:#222
    style B fill:#ede9fe,stroke:#7c3aed,color:#222
    style D fill:#dbeafe,stroke:#2563eb,color:#222
    style H fill:#fff7cc,stroke:#eab308,color:#222
    style I fill:#dcfce7,stroke:#16a34a,color:#222
    style J fill:#fce7f3,stroke:#db2777,color:#222
```

</div>

### 🔄 Workflow Explanation

1. **Source Data:** Structured Swiggy CSV datasets are stored in the Fabric Lakehouse.
2. **Data Ingestion:** Fabric pipelines copy dimension and fact datasets into the Data Warehouse.
3. **Data Cleaning:** SQL stored procedures remove duplicate records.
4. **Data Warehouse:** Data is organized into fact and dimension tables.
5. **Orchestration:** A master pipeline invokes the ingestion and cleanup pipelines.
6. **Visualization:** Power BI dashboards provide interactive business reporting.
7. **AI Analytics:** The AI Data Agent answers natural language questions using warehouse data.

---

## ⚙️ Technology Stack

<div align="center">

| Technology | Purpose |
|---|---|
| Microsoft Fabric | End-to-end data engineering platform |
| Fabric Lakehouse | Source data storage |
| Fabric Data Warehouse | Structured analytical storage |
| Fabric Data Pipelines | Data ingestion and orchestration |
| SQL / T-SQL | Data transformation and analysis |
| Python | AI agent and analytical processing |
| PySpark | Warehouse data access and processing |
| Power BI | Interactive dashboards |
| LangChain | LLM integration |
| Groq API | AI-powered SQL generation |
| Matplotlib | Analytical visualizations |
| Seaborn | Data visualization |

</div>

---

## 🚀 Data Engineering Implementation

### 1. Data Ingestion – PL_Injection

Implemented a Fabric pipeline to transfer five datasets from the Lakehouse into the Data Warehouse.

**Tables:**

- `dim_date`
- `dim_dish`
- `dim_location`
- `dim_restaurant`
- `fact_orders`

**Key operations:**
- CSV source configuration
- Lakehouse-to-Warehouse copy activities
- Column mapping
- Data type conversion

### 2. Data Cleaning – PL_Cleanup

Implemented SQL stored procedures to remove duplicate records from the Warehouse tables.

| Stored Procedure | Purpose |
|---|---|
| RemoveDuplicatedate | Remove duplicate date records |
| RemoveDuplicateDish | Remove duplicate dish records |
| RemoveDuplicateLocation | Remove duplicate location records |
| RemoveDuplicaterestaurant | Remove duplicate restaurant records |
| RemoveDuplicateFact | Remove duplicate order records |

### 3. Pipeline Orchestration – PL_Orchestration

Created a master pipeline to coordinate the data processing workflow.

**Pipeline execution:**

`PL_Orchestration → PL_Injection → PL_Cleanup`

This helps organize the ingestion and cleaning operations into a single workflow.

### 4. Lakehouse-to-Warehouse – LH_to_WH

Included an additional pipeline containing:

- Five Copy activities
- Five SQL stored procedure activities
- Lakehouse source configuration
- Warehouse destination configuration

---

## 🗄️ Data Warehouse Design

The project uses a fact-and-dimension structure for analytical reporting.

<div align="center">

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_ORDERS : contains
    DIM_DISH ||--o{ FACT_ORDERS : contains
    DIM_LOCATION ||--o{ FACT_ORDERS : contains
    DIM_RESTAURANT ||--o{ FACT_ORDERS : contains

    DIM_DATE {
        string date_id
        date order_date
    }

    DIM_DISH {
        string dish_id
        string category
        string dish_name
    }

    DIM_LOCATION {
        string location_id
        string state
        string city
        string location
    }

    DIM_RESTAURANT {
        string restaurant_id
        string restaurant_name
    }

    FACT_ORDERS {
        string order_id
        string date_id
        string location_id
        string restaurant_id
        string food_id
        decimal price
        decimal rating
        int rating_count
    }
```

</div>

### Data Model

**Dimension Tables**
- `dim_date`
- `dim_dish`
- `dim_location`
- `dim_restaurant`

**Fact Table**
- `fact_orders`

The fact table stores order-related information and references the dimension tables for analytical reporting.

---

## 📊 Power BI Dashboard

The repository contains two Power BI report files:

- `Swiggy_dashboard.pbix`
- `swiggy_data.pbix`

The dashboards support analysis of:

- Sales and revenue performance
- Order trends
- Restaurant performance
- Customer analytics
- Food category performance
- Location-based analysis
- Business KPIs

<div align="center">

**Explore the Power BI reports**

</div>

Open the PBIX files in Power BI Desktop to explore their actual report pages, filters, and visualizations.

---

## 🤖 AI-Powered Swiggy Data Agent

An additional feature of this project is an AI-powered conversational data analysis agent.

It allows users to ask business questions in natural language instead of manually writing SQL queries.

### 🧠 How It Works

```mermaid
flowchart TD
    A["💬 User Question"] --> B["🤖 Groq LLM"]
    B --> C["📝 SQL Generation"]
    C --> D["🔒 SQL Validation"]
    D --> E["⚡ Spark SQL Execution"]
    E --> F["📊 Results & Charts"]
    F --> G["💡 AI-Generated Explanation"]

    style A fill:#fff0e6,stroke:#fc8019,color:#222
    style B fill:#ede9fe,stroke:#7c3aed,color:#222
    style D fill:#dbeafe,stroke:#2563eb,color:#222
    style G fill:#dcfce7,stroke:#16a34a,color:#222
```

### Key Features

- Natural language to SQL generation
- Groq LLM integration using LangChain
- SQL query validation
- Spark SQL execution
- Dynamic analytical results
- Automatic chart generation
- AI-generated business explanations

### Supported Visualizations

- 📊 Bar charts
- 📈 Line charts
- 🥧 Pie charts
- 📋 Tabular results

### Example Questions

```text
1. What is the total number of orders and total revenue?

2. What are the top 10 restaurants by revenue?

3. Show me the distribution of ratings.

4. Which locations generate the highest revenue?

5. What is the average order price?
```

**AI Agent Notebook:** `Swiggy_agent.ipynb`

---

## 📂 Repository Structure

```text
Swiggy-End-to-End-Data-Engineering-Analytics/
│
├── LH_ to_WH.zip
│
├── PL_Injection.zip
│
├── PL_Cleanup.zip
│
├── PL_Orchestration.zip
│
├── Swiggy_agent.ipynb
│
├── Swiggy_dashboard.pbix
│
├── swiggy_data.pbix
│
├── swiggy_T_sql.sql
│
└── README.md
```

---

## 🛠️ Getting Started

### Prerequisites

- Microsoft Fabric workspace
- Fabric Lakehouse
- Fabric Data Warehouse
- Power BI Desktop
- Python 3.10+
- Groq API key for the AI agent

### 1. Clone the Repository

```bash
git clone https://github.com/trupti-connect/Swiggy-End-to-End-Data-Engineering-Analytics.git

cd Swiggy-End-to-End-Data-Engineering-Analytics
```

### 2. Import Fabric Pipelines

Extract the pipeline ZIP files and import the corresponding pipeline definitions into your Microsoft Fabric workspace.

Configure the required Lakehouse and Warehouse connections.

### 3. Execute the Data Pipeline

Run the master orchestration pipeline to execute the ingestion and cleanup workflows.

### 4. Explore SQL Scripts

Open `swiggy_T_sql.sql` to review the SQL operations, table checks, and date conversion logic.

### 5. Open Power BI Reports

Open the `.pbix` files in Power BI Desktop and configure the required data connections.

### 6. Configure the AI Agent

Install the required Python libraries:

```bash
pip install langchain langchain-groq pandas matplotlib seaborn
```

Configure your Groq API key using an environment variable:

```python
import os
from langchain_groq import ChatGroq

api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)
```

For local development, store the key in a `.env` file and load it securely. Never commit the `.env` file or API key to GitHub.

---

## 📈 Business Value

This project demonstrates how raw food delivery data can be transformed into structured and meaningful business intelligence.

**Business outcomes supported by the solution:**

- Better visibility into sales and order trends.
- Restaurant and location performance analysis.
- Improved data organization through dimensional modeling.
- Repeatable ingestion and data cleaning workflows.
- Faster analytical exploration through AI-assisted SQL.

---

## 🔮 Future Enhancements

- Real-time data ingestion
- Incremental data loading
- Advanced data quality monitoring
- Automated pipeline failure notifications
- Enhanced AI conversational interface
- Additional predictive analytics

---

## 👩‍💻 About the Developer

<div align="center">

### Trupti Choure

**Aspiring Data Analyst | Data Engineer | AI/ML Enthusiast**

Passionate about building end-to-end data solutions using Python, SQL, Microsoft Fabric, Power BI, and Generative AI.

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-trupti--connect-181717?style=for-the-badge&logo=github)](https://github.com/trupti-connect)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/trupti-choure-7466aa402)

<br/>

**⭐ If you find this project interesting, don't forget to star the repository!**

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=FC8019&height=120&section=footer&text=Thanks%20for%20Visiting!&fontSize=25&fontColor=ffffff&animation=fadeIn" width="100%"/>

**Turning Data into Insights | Building Intelligent Data Solutions**

</div>
