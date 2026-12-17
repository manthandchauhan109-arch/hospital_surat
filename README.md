# 🏥 Hospital Surat Management App

A multi-page **Patient & Hospital Record Management** web application built with Python, [Streamlit](https://streamlit.io/), and Pandas. It uses `st.navigation` and `st.Page` to organize patient registration and hospital record generation into separate pages backed by CSV storage.

## Features

- **Multi-Page Navigation (`st.navigation` / `st.Page`)**:
  - **Add Patient (`add_pasints.py`)**: Register patients with name, address, email, and phone number (`pasint.csv`), preserving phone numbers as strings.
  - **Generate Hospital Record (`generate_hospital.py`)**: Add hospital records with a unique hospital ID, patient number, patient name, and today's date (`hospital.csv`), preventing duplicate hospital IDs.
- **Live Data Preview**: Displays the updated patient or hospital dataframe immediately after submission.

## Project Structure

```text
hopital surat/
├── main.py                        # Root navigation entrypoint
├── final/                         # Main multi-page app
│   ├── main_1.py                  # Navigation entrypoint (loads pages in final/)
│   ├── add_pasints.py             # Add patient page (writes pasint.csv)
│   └── generate_hospital.py       # Hospital record page (writes hospital.csv)
├── others/                        # Earlier draft scripts
│   ├── add_pasints.py
│   └── generate.hospital.py
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── README.md                      # Project documentation
```

## Prerequisites

- Python 3.8+
- `streamlit`
- `pandas`

## Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/manthandchauhan109-arch/hospital_surat.git
   cd hospital_surat
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**
   Since `st.Page` expects `add_pasints.py` and `generate_hospital.py` in the same folder as `main_1.py`, run the `final/` entrypoint:
   ```bash
   streamlit run final/main_1.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Code Overview

- **`final/main_1.py`**: Configures `st.Page` entries (`add_pasints.py` and `generate_hospital.py`) under `"Patient"` and `"Hospital"` navigation groups and runs `st.navigation`.
- **`final/add_pasints.py`**: Loads `pasint.csv` via `load_patients()`, validates required fields (`name`, `email`, `phone`), appends new rows, and saves back to CSV.
- **`final/generate_hospital.py`**: Loads `hospital.csv` via `load_hospital()`, checks for duplicate hospital IDs, stamps the current date (`date.today().isoformat()`), and saves back to CSV.
