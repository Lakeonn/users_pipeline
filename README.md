# End-to-End User Analytics Pipeline

A production-style data engineering project that ingests user activity data, loads it into Snowflake, transforms and validates data using dbt, and delivers analytics through Power BI.

The primary objective of this project was to build a complete analytics platform using modern data engineering practices rather than focusing solely on individual tools. Every component was selected to mimic patterns commonly used in production environments.

## Live Documentation
https://lakeonn.github.io/users_pipeline/

## Architecture

Source data is generated using Python and loaded into Snowflake, where it is organized using a Medallion Architecture consisting of Bronze, Silver, and Gold layers. Data transformations, testing, documentation, and deployment are managed through dbt and GitHub Actions. Business users consume curated datasets through Power BI dashboards.

## Why Python?

Python is used for data generation and ingestion because it is one of the most widely adopted languages in data engineering. It provides flexibility for API integrations, file processing, orchestration, automation, and custom business logic.

## Why Snowflake?

Snowflake serves as the central cloud data warehouse.

It was chosen because it provides scalable storage and compute resources, supports ELT workloads, and separates compute from storage, allowing transformations and analytics workloads to scale independently. Snowflake also supports modern data engineering patterns such as staging, incremental processing, automation, and workload isolation.

## Why the Medallion Architecture?

The project uses Bronze, Silver, and Gold layers to separate concerns and improve maintainability.

**Bronze** stores raw source data with minimal transformation. This preserves the original records for auditing, troubleshooting, and reprocessing.

**Silver** applies cleansing, standardization, deduplication, and business rules. This layer creates trusted and reusable datasets.

**Gold** contains analytics-ready tables optimized for reporting and business consumption. Separating the presentation layer from transformation logic makes reporting more stable and maintainable.

## Why dbt?

dbt was selected to manage SQL transformations as code.

Using dbt enables version control, modular development, testing, documentation, and deployment of transformation logic. It also introduces software engineering practices into analytics workflows, making transformations easier to maintain and scale.

The project includes:

- Incremental models to improve efficiency
- Data quality tests
- Source validation
- Model documentation
- Automated lineage tracking

## Why GitHub Actions?

GitHub Actions provides CI/CD automation for the project.

Automated workflows reduce manual deployment effort and ensure that code is validated before reaching production environments. The pipeline executes data loading processes, dbt transformations, and testing in a consistent and repeatable manner.

This approach mirrors modern engineering teams where deployments are automated and governed through source control.

## Why Separate Test and Production Environments?

Separate environments were implemented to reduce deployment risk.

All development and validation occur within the test environment before changes are promoted to production. This allows defects to be identified early while protecting production data assets and downstream reporting.

## Why Data Quality Testing?

Data quality is enforced through dbt tests to ensure reporting accuracy and trustworthiness.

Tests validate:

- Primary key uniqueness
- Required fields
- Referential integrity
- Accepted values
- Source integrity

By automating these checks, issues can be detected before impacting downstream analytics.

## Why dbt Documentation?

dbt Docs provides an automatically generated data catalog and lineage view.

This improves transparency by allowing users to understand where data originates, how models are related, and how information flows through the platform. Documentation becomes part of the development lifecycle rather than a separate manual process.

## Why Power BI?

Power BI provides the final analytics and reporting layer.

Business users typically interact with dashboards rather than raw warehouse tables. Power BI was selected to demonstrate how curated warehouse models can be transformed into actionable insights through visual analytics and KPI reporting.

## Key Features

- End-to-end ELT pipeline
- Snowflake cloud data warehouse
- Medallion architecture implementation
- Incremental dbt models
- Automated data quality testing
- CI/CD with GitHub Actions
- Separate test and production environments
- Interactive dbt documentation and lineage
- Power BI reporting layer
- Version-controlled analytics engineering workflow

## Learning Objectives

This project was designed to demonstrate practical experience with:

- Data warehousing
- Analytics engineering
- ELT design patterns
- Data modeling
- CI/CD practices
- Data quality management
- Cloud analytics platforms
- Documentation and lineage
- Business intelligence delivery

## Outcome

The result is a fully automated analytics platform that demonstrates how modern data engineering and analytics engineering practices can be combined to build reliable, testable, documented, and scalable data solutions.
