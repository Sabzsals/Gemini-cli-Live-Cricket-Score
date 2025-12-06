# Live Cricket Scores and News

This is a Flask web application that displays live international cricket scores and Pakistan-specific news.

## Setup and Run

1.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    ```

2.  **Activate the virtual environment:**

    *   On Windows:
        ```bash
        .\venv\Scripts\activate
        ```
    *   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**

    ```bash
    flask run
    ```

    The application will be available at `http://127.0.0.1:5000`.

The application uses remote URLs for the Pakistan flag and a placeholder for news images, so no local image files are required.