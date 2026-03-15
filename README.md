# Electric Analysis

This program takes in your hourly temperature and kWh usage for a week, and turns it into actionable insight by returning metrics.

## How to use

1. **Clone the repo**
    ```sh
    git clone <repository-url>
    cd electric-analysis
    ```

2. **Copy and paste the hourly usage from OUC into `hourly.txt`**
    - Make sure your `hourly.txt` file is in the project directory.

3. **Run the `createWeekly.py` script to create the `hourly.json` file**
    ```sh
    python3 createWeekly.py
    ```
    - This will read `hourly.txt` and generate `hourly.json`.

4. **Run the `review.py` script for information**
    ```sh
    python3 review.py
    ```
    - This will analyze the data and output metrics.

**Requirements:**
- Python 3.x must be installed.
- Ensure any required dependencies are installed (see `requirements.txt`).