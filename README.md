# Big Data & EDW Learning Progress Report

**Learner:** Nischal Paliwal  
**Roadmap:** Big Data & EDW
**Report type:** Mentor & RM review  
**Report date:** 19 November 2026

---

## 1. SQL: Basic to Advanced (Project-Ready)

### 1.1 Topics

| # | Level | Topic | Key concepts |
| :-: | :-- | :-- | :-- |
| 1 | Basic | SQL & RDBMS Basics | Tables, rows, columns, MySQL/PostgreSQL setup |
| 2 | Basic | SELECT, WHERE, ORDER BY | Filtering, sorting, DISTINCT, comparison operators |
| 3 | Basic | Data Types & Constraints | INT, VARCHAR, DATE; NOT NULL, UNIQUE, DEFAULT, CHECK |
| 4 | Basic | Keys & Relationships | Primary key, foreign key, referential integrity |
| 5 | Basic | Aggregation | COUNT, SUM, AVG, MIN, MAX, GROUP BY, HAVING |
| 6 | Basic | Joins | INNER, LEFT, RIGHT, FULL, SELF |
| 7 | Intermediate | Subqueries | SELECT/WHERE/FROM subqueries, correlated subqueries |
| 8 | Intermediate | Set Operations | UNION, UNION ALL, INTERSECT, EXCEPT |
| 9 | Intermediate | CTEs | WITH clause, multiple and recursive CTEs |
| 10 | Intermediate | Window Functions | ROW_NUMBER, RANK, DENSE_RANK, PARTITION BY, LAG/LEAD |
| 11 | Intermediate | DML & Upserts | INSERT, UPDATE, DELETE, MERGE/UPSERT |
| 12 | Intermediate | Views & Indexes | CREATE VIEW, clustered vs non-clustered indexes, execution plans (intro) |
| 13 | Intermediate | Transactions | ACID, COMMIT, ROLLBACK, isolation levels |
| 14 | Advanced | SCD Patterns in SQL | SCD Type 1 and 2 using MERGE, effective-dated columns |
| 15 | Advanced | Analytical SQL | PERCENT_RANK, NTILE, PIVOT/UNPIVOT |
| 16 | Advanced | Stored Procedures & Functions | Parameterized procedures, scalar and table-valued functions |
| 17 | Advanced | Data Warehousing SQL | Querying star/snowflake schemas, fact-dimension joins at scale |

### 1.2 Hands-on Projects

Dataset for all three: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).

**Project 1: SQL Filtering & Aggregation on Retail Data**
- Loaded the Superstore data into a SQL database and explored the schema.
- Applied `WHERE` filters on region, category and order date.
- Aggregated sales, quantity and profit with `GROUP BY` and `HAVING`; sorted and limited results to find top products and categories.
- Answered business questions: monthly sales trend and top 5 customers by sales.
- Validated row counts and checked for duplicates.
- Deliverable: SQL script, query results and brief insights.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress/tree/main/SQL`

**Project 2: Advanced SQL: Subqueries, CTEs & Window Functions**
- Created `Customers`, `Orders` and `Products` tables from the raw dataset.
- Used a subquery to find customers with above-average order value.
- Used a CTE to compute total sales per customer.
- Applied `ROW_NUMBER`/`RANK` to find the top 3 orders per customer.
- Combined JOIN + CTE + window functions in one final report query to answer: top customers, single-order customers, above-average-sales customers.
- Deliverable: SQL script, results and brief insights.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress/tree/main/SQL`

**Project 3: SCD Type 2 Upsert Simulation using MERGE**
- Created a customer dimension with `effective_date`, `end_date` and current-flag columns and loaded an initial batch.
- Simulated a changes file with updated customer attributes.
- Wrote a `MERGE` statement that closes out old rows and inserts new versions.
- Validated history with point-in-time queries.
- Deliverable: SQL script, before/after table snapshots and a short explanation.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress/tree/main/SQL`

---

## 2. Azure: ADLS Gen2, ADF & Synapse

### 2.1 Topics

| # | Level | Topic | Key concepts |
| :-: | :-- | :-- | :-- |
| 1 | Basic | Azure Fundamentals | Portal, resource groups, subscriptions, IaaS/PaaS/SaaS |
| 2 | Basic | ADLS Gen2 | Blob vs ADLS Gen2, hierarchical namespace, containers |
| 3 | Basic | ADLS Gen2 Security | RBAC, ACLs, SAS tokens, Managed Identity |
| 4 | Basic | ADF Fundamentals | Pipelines, activities, datasets, linked services |
| 5 | Intermediate | ADF Copy Activity | Source/sink configuration, file formats, Copy Data tool |
| 6 | Intermediate | Mapping Data Flows | Join, filter, derive column, aggregate |
| 7 | Intermediate | ADF Parameterization | Pipeline/dataset parameters, dynamic content |
| 8 | Intermediate | ADF Triggers | Schedule, tumbling window, event-based |
| 9 | Intermediate | Integration Runtime | Azure IR vs self-hosted IR vs Azure-SSIS IR |
| 10 | Intermediate | Synapse Fundamentals | Workspace, serverless vs dedicated SQL pool |
| 11 | Advanced | Metadata-driven Framework | Config-table-driven pipeline pattern |
| 12 | Advanced | ADF Monitoring & Error Handling | Alerts, retries, Log Analytics, failure notifications |
| 13 | Advanced | ADF CI/CD | Git integration, ARM templates, Azure DevOps release pipelines |
| 14 | Advanced | Synapse Spark Pools | Synapse Spark vs SQL pools, when to use each |
| 15 | Advanced | Governance & Cost | Cost management basics, Purview/Unity Catalog overview |

### 2.2 Hands-on Projects

**Project 1: ADLS + ADF: End-to-End Copy Pipeline**
- Dataset: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).
- Created a resource group and an ADLS Gen2 storage account with a container organised into Bronze/Silver/Gold folders.
- Uploaded the Superstore CSV to Bronze.
- Created an ADF instance with a linked service to ADLS and built a pipeline using Get Metadata and Copy Data.
- Assigned RBAC roles (Reader/Contributor) for ADF-to-storage access.
- Executed and monitored the pipeline and validated the output file.
- Deliverable: screenshots (resource group, storage, ADF, pipeline run) and a short summary.
- Repository: `https://github.com/NischalPaliwal/azure-data-factory-code`
- Image:
  <img width="1917" height="921" alt="Screenshot 2026-11-18 230824" src="https://github.com/user-attachments/assets/bb223a58-ff36-4a2d-9a60-e8d960d0a9ed" />

**Project 2: Metadata-Driven Ingestion Framework**
- Created a control table listing source file names and target locations.
- Built a pipeline that reads it with `Lookup` and loops with `ForEach`, calling a parameterized `Copy` activity driven by the config values.
- Added logging of success/failure per file (row counts and run timestamps).
- Tested with 3 or more sample files.
- Deliverable: pipeline export, config table and execution log.
- Repository: `https://github.com/NischalPaliwal/azure-data-factory-code`
- Images:
  <img width="1917" height="923" alt="Screenshot 2026-11-18 225124" src="https://github.com/user-attachments/assets/7d45467f-8a54-4679-98b3-71c09edded16" />
  <img width="1917" height="922" alt="Screenshot 2026-11-18 225139" src="https://github.com/user-attachments/assets/7322ff88-d09c-4574-973a-4b79a5ebd05a" />

**Project 3: Incremental Ingestion Pipeline with Watermarks**
- Implemented watermark-based incremental load on `dbo.Orders` using two `Lookup` activities, a `Copy` activity with upsert, and a stored procedure that updates the watermark only after a successful copy.
- Repository: `https://github.com/NischalPaliwal/azure-data-factory-code`
- Images:
  <img width="1917" height="922" alt="Screenshot 2026-11-19 151213" src="https://github.com/user-attachments/assets/0426418f-0de9-4281-b9cf-d8877d58b70c" />
  <img width="1476" height="862" alt="Screenshot 2026-11-19 152551" src="https://github.com/user-attachments/assets/9b3b020f-511c-4732-bd58-dd4024b8e43d" />
  
---

## 3. Data Modelling

### 3.1 Topics

| # | Level | Topic | Key concepts |
| :-: | :-- | :-- | :-- |
| 1 | Basic | Data Modeling Foundations | Conceptual, logical, physical models |
| 2 | Basic | ER Modeling | Entities, attributes, relationships, cardinality (1:1, 1:M, M:M) |
| 3 | Basic | Keys | Primary, composite, surrogate vs natural keys |
| 4 | Basic | Normalization | 1NF, 2NF, 3NF |
| 5 | Intermediate | OLTP vs OLAP | Differences, use cases, design goals |
| 6 | Intermediate | Denormalization | When and why to denormalize for analytics |
| 7 | Intermediate | Dimensional Modeling | Star vs snowflake schema |
| 8 | Advanced | Lakehouse Modeling | Medallion architecture: Bronze/Silver/Gold |
| 9 | Advanced | Unity Catalog Modeling | Metastore > Catalog > Schema > Table |
| 10 | Advanced | Data Vault (Intro) | Hubs, links, satellites |
| 11 | Advanced | Performance-aware Modeling | Partitioning keys, Z-order/clustering, file sizing |

### 3.2 Hands-on Projects

**Project 1: ER Diagram & Normalization for an Orders System**
- Gathered requirements for Customers, Orders, Products and OrderItems.
- Drew an ER diagram with cardinalities.
- Normalized the design to 3NF and defined primary/foreign keys for each table.
- Deliverable: ER diagram, table DDL and a short write-up.
- Image:
  <img width="986" height="1583" alt="My First Board" src="https://github.com/user-attachments/assets/e3bec2b8-3c86-4a53-8f81-7ba7b7050da1" />
- DDL:
  ```
  CREATE TABLE customers (
    customer_id  INT IDENTITY(1,1) PRIMARY KEY,
    email        VARCHAR(255) NOT NULL UNIQUE,
    full_name    VARCHAR(150) NOT NULL
  );
  
  CREATE TABLE addresses (
      address_id   INT IDENTITY(1,1) PRIMARY KEY,
      customer_id  INT NOT NULL,
      address      VARCHAR(200) NOT NULL,
      city         VARCHAR(100) NOT NULL,
      postal_code  VARCHAR(20) NOT NULL,
      country      VARCHAR(2) NOT NULL,
      FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
  );
  
  CREATE TABLE categories (
      category_id  INT IDENTITY(1,1) PRIMARY KEY,
      name         VARCHAR(100) NOT NULL UNIQUE
  );
  
  CREATE TABLE products (
      product_id   INT IDENTITY(1,1) PRIMARY KEY,
      category_id  INT NOT NULL,
      sku          VARCHAR(50) NOT NULL UNIQUE,
      name         VARCHAR(200) NOT NULL,
      list_price   DECIMAL(10,2) NOT NULL,
      FOREIGN KEY (category_id) REFERENCES categories(category_id)
  );
  
  CREATE TABLE orders (
      order_id         INT IDENTITY(1,1) PRIMARY KEY,
      customer_id      INT NOT NULL,
      ship_address_id  INT NOT NULL,
      status           VARCHAR(20) NOT NULL DEFAULT 'pending',
      ordered_at       DATETIME NOT NULL DEFAULT GETDATE(),
      FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
      FOREIGN KEY (ship_address_id) REFERENCES addresses(address_id)
  );
  
  CREATE TABLE order_items (
      order_id    INT NOT NULL,
      product_id  INT NOT NULL,
      quantity    INT NOT NULL,
      unit_price  DECIMAL(10,2) NOT NULL,
      PRIMARY KEY (order_id, product_id),
      FOREIGN KEY (order_id) REFERENCES orders(order_id),
      FOREIGN KEY (product_id) REFERENCES products(product_id)
  );
  ```
- Writeup:
  1. 1NF: All columns are atomic. There are no repeating groups such as product1, product2. Items live in rows of order_items.
  2. 2NF: order_items has the composite key (order_id, product_id). Its non-key columns, quantity and unit_price, depend on the whole key. Product attributes such as name and category live in products, since they depend only on product_id.
  3. 3NF: No non-key column depends on another non-key column.
 
**Project 2: Star Schema Design for Retail Sales**
- Dataset: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).
- Defined the business process and grain (one row per order line).
- Designed a Sales fact table with measures (sales, quantity, profit).
- Designed Customer, Product, Date and Region dimensions and identified SCD needs for Customer.
- Mapped source columns from the raw file to the fact and dimension tables.
- Deliverable: star schema diagram, table DDL and mapping document.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress/Data_Modeling`

**Project 3: Implement SCD Type 2 for the Customer Dimension**
- Dataset: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).
- Added effective date, end date and current-flag columns to the Customer dimension and loaded the initial data.
- Simulated an attribute change (for example, a customer segment change).
- Applied MERGE-based SCD2 logic and validated historical and current records.
- Deliverable: updated dimension table, validation queries and a short explanation.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress/Data_Modeling`

---

## 4. Python & PySpark

### 4.1 Topics

| # | Level | Topic | Key concepts |
| :-: | :-- | :-- | :-- |
| 1 | Basic | Python Fundamentals | Variables, data types, operators, control flow (if/else, loops) |
| 2 | Basic | Functions & Exceptions | Functions, modules, try/except |
| 3 | Basic | Data Structures | Lists, dicts, tuples, sets, comprehensions |
| 4 | Intermediate | Spark Fundamentals | Driver, executor, cluster manager, jobs/stages/tasks |
| 5 | Intermediate | PySpark Basics | SparkSession, reading/writing CSV/JSON/Parquet/Delta |
| 6 | Intermediate | PySpark DataFrame API | select, filter, withColumn, groupBy, agg, join |
| 7 | Intermediate | Transformations vs Actions | Lazy evaluation, narrow vs wide transformations |
| 8 | Intermediate | Schema Handling | StructType/StructField, schema inference vs explicit schema |
| 9 | Advanced | Delta Lake with PySpark | MERGE (upsert), UPDATE, DELETE, time travel |
| 10 | Advanced | Delta Table Maintenance | OPTIMIZE, ZORDER, VACUUM |
| 11 | Advanced | Performance Tuning | Partitioning, caching, broadcast joins, data skew |
| 12 | Advanced | UDFs | UDFs vs built-in functions, pandas UDFs |
| 13 | Advanced | Structured Streaming | Streaming basics, Auto Loader, triggers, checkpointing |
| 14 | Advanced | Metadata-driven Notebooks | Parameterizing notebooks with widgets/config tables |

### 4.2 Hands-on Projects

**Project 1: Bronze-to-Silver PySpark Pipeline**
- Dataset: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).
- Read the raw Superstore CSV into a PySpark DataFrame with an explicit schema.
- Wrote the data unmodified as a Bronze Delta table.
- Cleaned and standardized the data (nulls, data types, duplicates) for the Silver layer and wrote it as a Silver Delta table.
- Validated row counts and data quality between layers.
- Deliverable: PySpark notebook, Bronze/Silver Delta tables and a validation summary.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress`

**Project 2: Delta MERGE Upsert in PySpark**
- Dataset: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).
- Loaded the Silver Delta table from the previous project.
- Created a small changes dataset simulating new and updated records.
- Used `DeltaTable.merge()` to upsert the changes.
- Validated row counts, duplicates and updated values.
- Queried table history using `DESCRIBE HISTORY` and time travel.
- Deliverable: notebook, before/after row counts and a short explanation.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress`

---

## 5. Databricks

### 5.1 Topics

| # | Level | Topic | Key concepts |
| :-: | :-- | :-- | :-- |
| 1 | Basic | Databricks Fundamentals | Workspace, clusters, notebooks, DBFS overview |
| 2 | Basic | Clusters | Cluster types, autoscaling, cluster policies (concept) |
| 3 | Basic | Delta Lake Basics | ACID transactions on the lake, transaction log |
| 4 | Basic | Storage Access | Mounting ADLS (legacy) vs Unity Catalog external locations |
| 5 | Intermediate | Unity Catalog | Metastore > Catalog > Schema > Table hierarchy, governance model |
| 6 | Intermediate | Delta Table Operations | CREATE, MERGE, UPDATE, DELETE, time travel |
| 7 | Intermediate | Databricks Jobs & Workflows | Task dependencies, scheduling, parameters |
| 8 | Intermediate | Notebook Best Practices | Widgets, %run vs %pip, modular notebook design |
| 9 | Advanced | Medallion Architecture | End-to-end Bronze/Silver/Gold implementation patterns |
| 10 | Advanced | Delta Live Tables / Lakeflow | Declarative pipelines, expectations (data quality) |
| 11 | Advanced | Performance Tuning | OPTIMIZE, Z-Ordering, Liquid Clustering, partition pruning |
| 12 | Advanced | Auto Loader & Streaming | Incremental file ingestion, checkpointing, schema evolution |
| 13 | Advanced | CI/CD for Databricks | Databricks Repos, Databricks Asset Bundles (DABs) |
| 14 | Advanced | Databricks SQL | SQL warehouses, dashboards, queries on Gold tables |
| 15 | Advanced | Cost & Governance | Cluster policies, job vs all-purpose cost, audit logs |

### 5.2 Hands-on Projects

**Project 1: Medallion Pipeline in Databricks with Unity Catalog**
- Dataset: [Superstore dataset (Kaggle)](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).
- Created a catalog and schema in Unity Catalog.
- Ingested the Superstore CSV into a Bronze Delta table.
- Cleaned and transformed the data into a Silver Delta table (nulls, data types, duplicates).
- Aggregated into a Gold table (for example, a sales summary by region/category) using `MERGE` for incremental loads.
- Registered all tables under the catalog/schema with clear naming.
- Deliverable: 3 notebooks (Bronze/Silver/Gold), Unity Catalog tables and a short write-up.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress`

**Project 2: Orchestration with Databricks Workflows**
- Created a Databricks Job with 3 tasks (Bronze, Silver, Gold notebooks).
- Set task dependencies so each stage runs only after the previous one succeeds.
- Parameterized the job (for example, the input file path) using widgets.
- Added a schedule trigger.
- Ran the job and reviewed the run history and logs.
- Deliverable: job configuration screenshot, run history and a short summary.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress`
- Image:
  <img width="1670" height="868" alt="Screenshot 2026-12-09 131520" src="https://github.com/user-attachments/assets/684d6951-3b55-4619-ab9f-b424ff8dac39" />

**Project 3: Performance Tuning: OPTIMIZE & Z-Order**
- Recorded baseline query performance on the Gold table (a filter on region/category).
- Ran `OPTIMIZE` with `ZORDER BY` on the relevant columns.
- Re-ran the same query and compared execution time.
- Documented the before/after performance difference.
- Deliverable: notebook with before/after timings and a short explanation.
- Repository: `https://github.com/NischalPaliwal/CLE-Progress`
