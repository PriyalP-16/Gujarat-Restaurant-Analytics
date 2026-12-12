# Gujarat Restaurant Analytics

## Project Overview
An end-to-end data analytics project exploring restaurant listings across 10 cities in Gujarat, India. The project uses Python for data cleaning and exploratory analysis, MySQL for business queries, and Power BI for interactive dashboard reporting.

## Cities Covered
Ahmedabad, Surat, Vadodara, Rajkot, Jamnagar, Bhavnagar, Anand, Junagadh, Gandhidham, and Navsari.

## Dataset
- Source: IndiaRestros (https://indiarestros.com/downloads)
- Total records collected: 71,854
- Geographic coverage: 10 Gujarat cities
- Format: CSV

**Note:** This project uses IndiaRestros restaurant listing data. It is not an official Zomato dataset or an official Zomato partnership.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- MySQL
- HeidiSQL
- Microsoft Power BI

## Project Workflow
1. Collected restaurant listing data for 10 Gujarat cities.
2. Combined and inspected raw CSV data using Python.
3. Cleaned data and handled missing values and duplicates.
4. Performed exploratory data analysis.
5. Created city-wise, cuisine-wise, restaurant-type, price, and rating analysis.
6. Imported cleaned data into MySQL.
7. Executed SQL queries to answer business questions.
8. Developed an interactive Power BI dashboard with KPI cards, charts, and slicers.

## Dashboard Features
- Total restaurant listings
- Cities covered
- Average cost for two (where available)
- Listings with price information
- Restaurant distribution by city
- Average cost by city
- Restaurant type distribution
- Top cuisine combinations
- Interactive city, restaurant type, and price filters

## Project Structure

Gujarat_Restaurant_Analytics/
├── data/
│   ├── raw/
│   └── processed/
├── python/
├── sql/
├── powerbi/
├── screenshots/
└── README.md

## Key Data Considerations
- Missing prices and ratings are not treated as zero.
- Cuisine combinations in the source are initially analyzed as listed.
- Restaurant listing records are not guaranteed to represent unique physical locations.
- Results reflect the collected dataset and its available fields.

## Author
Data Analytics Portfolio Project
