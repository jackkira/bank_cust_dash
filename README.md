# Bank Customer Analytics Dashboard

This repository contains the source code for a web-based dashboard that provides analytics on a dummy bank customer dataset. The dashboard is built using Python, Plotly, and Dash, and can be run as a standalone Flask application or as a Dash application mounted within a FastAPI server.

## Dashboard Features

The interactive dashboard allows users to explore customer data through various filters and visualizations:

*   **Key Metrics**: View high-level statistics such as the total number of customers, active members, and credit card users.
*   **Geographical Filtering**:
    *   Analyze the gender distribution of customers within a selected country (France, Spain, Germany).
    *   View customer tenure distribution by country.
    *   See the number of products used by customers, broken down by gender and country.
    *   Explore the relationship between age, credit score, balance, and customer exit status in a scatter plot.
*   **Gender-Based Analysis**:
    *   Filter by gender to see the age distribution of customers.
    *   View the total account balance summed by geography for the selected gender.
*   **Credit Score Analysis**:
    *   Categorizes customers into credit score bands (e.g., "Good", "Poor").
    *   Analyze the percentage of active vs. exited customers for selected credit score categories.

### Dashboard Preview
![Dashboard Preview](https://raw.githubusercontent.com/jackkira/bank_cust_dash/main/Snap/Snap_01.PNG)


## Technical Stack

*   **Python**: The core programming language.
*   **Pandas**: For data manipulation and analysis.
*   **Plotly**: For creating interactive, publication-quality charts.
*   **Dash**: For building the web application and interactive UI components.
*   **Flask**: The underlying web server for the standalone Dash application.
*   **FastAPI**: Used as a modern, high-performance web framework to serve the Dash application.
*   **Gunicorn/Uvicorn**: WSGI/ASGI servers for running the applications.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/bank_cust_dash.git
    cd bank_cust_dash
    ```

2.  **Create a virtual environment:**
    It is highly recommended to use a virtual environment to manage project dependencies.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required packages:**
    All necessary Python packages are listed in `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

This project includes two ways to run the dashboard.

### 1. Standalone Flask Server

This is the simplest way to run the application for development and testing.

```bash
python Bank_cust_dash_FlaskAPI.py
```
The application will be available at `http://127.0.0.1:8080`.

### 2. Using the FastAPI Server

This approach demonstrates how to mount a Dash application within a larger FastAPI application.

```bash
uvicorn app_fastapi:app --host 0.0.0.0 --port 8000
```
The FastAPI server will start, and the Dash dashboard will be available at `http://127.0.0.1:8000/dash/`.

## Project Structure

*   `Bank_customer_dataset.csv`: The raw dataset used for the dashboard.
*   `Bank_cust_dash_FlaskAPI.py`: The main script for the standalone Dash/Flask application.
*   `Bank_cust_dash_FastAPI.py`: A module containing a factory function (`create_dash_app`) that builds the Dash application object.
*   `app_fastapi.py`: The FastAPI server script that imports and mounts the Dash app from `Bank_cust_dash_FastAPI.py`.
*   `requirements.txt`: A list of all Python dependencies.
*   `README.md`: This file.
*   `Snap/`: A directory containing screenshots of the dashboard.