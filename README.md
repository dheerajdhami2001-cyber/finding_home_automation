# Zillow Rental Research Automation

A comprehensive data entry bot built with Python, BeautifulSoup, and Selenium. This tool automates the process of finding rental properties and compiling them into a structured database.

It first scrapes a list of rental properties (addresses, prices, and links) from a Zillow clone website, processes the data to ensure it is clean and uniform, and then automatically fills out a Google Form for every single listing found.

## Demo

![Automation Demo](demo.gif)

## Project Context

**Target Website:** To ensure consistent scraping without being blocked by complex CAPTCHAs during development, this project targets a **Zillow Clone** website created specifically for educational practice.

**Data Destination:** The data is sent to a custom Google Form, which can be linked to a Google Sheet, effectively creating an Excel spreadsheet of all rental listings automatically.

## Key Features

-   **Web Scraping:** Uses `BeautifulSoup` and `Requests` to extract specific data points (Address, Price per Month, Property Link) from HTML.
-   **Data Cleaning:** Processes raw string data to remove unnecessary characters (like "$", "+", "/mo") for clean entry.
-   **Form Automation:** Uses `Selenium` to open a Google Form, fill in the fields, submit the form, and loop back to submit the next entry automatically.

## Technologies Used

-   **Python 3.x**
-   **Beautiful Soup 4:** For parsing HTML and scraping data.
-   **Selenium WebDriver:** For controlling the Chrome browser and automating form interaction.
-   **Requests:** For retrieving the webpage content.

## Project Setup

To run this project, you need to set up your own Google Form and environment.

### 1. Prerequisites

-   Python 3.x
-   Google Chrome installed.
-   `pip` (Python package installer).

### 2. Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/dheerajdhami2001-cyber/zillow-data-entry.git
    ```

2.  **Navigate into the project directory:**
    ```bash
    cd zillow-data-entry
    ```

3.  **Install dependencies:**
    ```bash
    pip install requests beautifulsoup4 selenium
    ```

### 3. Create Your Google Form

1.  Go to Google Forms and create a new blank form.
2.  Add three "Short Answer" questions in this exact order:
    1.  **Address**
    2.  **Price per Month**
    3.  **Property Link**
3.  Click "Send", then the "Link" icon, and copy the URL of your form.

### 4. Configuration (Crucial Step)

Open `main.py` and make the following changes:

1.  **Update Form URL:**
    Replace the URL in `driver.get(...)` with the link to **your** specific Google Form.
    ```python
    driver.get("YOUR_GOOGLE_FORM_LINK_HERE")
    ```

2.  **Update Selectors (Important):**
    Google Forms often generates dynamic class names (e.g., `whsOnd.zHQkBf`). These might be different for your form or might change over time.
    
    If the script crashes saying it cannot find an element:
    -   Open your Google Form in Chrome.
    -   Right-click the input field and select **Inspect**.
    -   Copy the `XPath` or finding a stable `class` name.
    -   Update the `driver.find_element` lines in the Python code with your specific selectors.

## How to Run

1.  Run the script:
    ```bash
    python main.py
    ```
2.  **Watch:** The browser will launch. You will see it navigate to the Zillow clone (internally), scrape the data, and then open your Google Form to start filling in the data entry by entry.

## Acknowledgments

This project was inspired by and completed with the guidance of the **[100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/)** by Dr. Angela Yu. Special thanks for providing the Zillow Clone static site for reliable scraping practice.
