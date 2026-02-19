# Birthday Extractor from Sieweb

This Python script extracts birthday data from the Sieweb platform (*.sieweb.com.pe) using their API. It fetches birthday information for all 12 months and saves the data to a CSV file.

## Features

- Fetches birthday data for all months (January to December)
- Extracts key fields: DIAMES (day/month), USUNOM (user name), FECNAC (birth date)
- Saves data to CSV format
- Uses environment variables for secure authentication

## Prerequisites

- Python 3.6 or higher
- Internet connection to access the Sieweb API

## Setup

1. Clone or download this repository to your local machine.

2. Install the required dependencies:

   **Using pip:**
   ```bash
   pip install -r requirements.txt
   ```

   **Using uv:**
   ```bash
   uv pip install -r requirements.txt
   ```

3. Create a `.env` file in the same directory as `extractor.py` with your authentication credentials:

   ```
   sie-token=YOUR_SIE_TOKEN_HERE
   cookie=YOUR_COOKIE_VALUE_HERE
   ```

   **How to obtain the credentials:**
   - Log in to https://*.sieweb.com.pe in your web browser
   - Open the browser's developer tools (F12)
   - Go to the Network tab
   - Navigate to the intranet panel or birthday section
   - Look for API requests to `/lms/api/muro/getlistCumpleanosMuro`
   - Copy the `sie-token` from the request headers
   - Copy the `cookie` value (usually PHPSESSID) from the request headers

## Usage

### Running with Python

```bash
python extractor.py
```

### Running with uv

If you have uv installed, you can run the script directly:

```bash
uv run extractor.py
```

Or use uv to execute Python:

```bash
uv python extractor.py
```

## Output

The script will create a file named `cumpleanos_data.csv` containing the extracted birthday data with the following columns:

- **DIAMES**: Day and month in DD/MM format (e.g., "15/03")
- **USUNOM**: Full name of the person
- **FECNAC**: Birth date in ISO format

Example output:
```
DIAMES,USUNOM,FECNAC
09/01,GRADOS GRADOS, Alumna,2021-01-09T05:00:00.000Z
14/01,GRADES GRADES, Alumno,2021-01-14T05:00:00.000Z
```

## Troubleshooting

- **Authentication Error**: Ensure your `.env` file contains valid `sie-token` and `cookie` values. These may expire and need to be refreshed from a new browser session.
- **No Data**: Check your internet connection and verify that the API endpoint is accessible.
- **Permission Issues**: Make sure you have write permissions in the directory where the script is running.

## Security Note

Keep your `.env` file secure and never commit it to version control. The `.gitignore` file is configured to exclude it automatically.

## License

This project is provided as-is for educational and personal use.