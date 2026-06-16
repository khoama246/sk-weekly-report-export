# Export SK Weekly Report

## Overview

**Export SK Report** is a simple Python automation tool that generates a project status report from an Excel workbook.

The application reads data from predefined worksheets in `skylark_report.xlsx`, extracts project progress, issues, and additional notes, then generates a formatted text report (`template.txt`) containing:

* Project overview and current status
* Current tasks and next plans
* Team member assignments
* Schedule adherence status
* Project issues and mitigation actions
* Resource overload information
* Additional notes

After the report is generated, the application automatically opens the output file for review.

### Excel Structure

The workbook is expected to contain the following sheets:

| Sheet Name | Purpose                    |
| ---------- | -------------------------- |
| Booking    | Project status information |
| Workcard   | Project status information |
| Buddycom   | Project status information |
| Issues     | Project risks and actions  |
| Other      | Additional notes           |

The report is generated based on data stored in predefined rows and columns of these worksheets.

---

## Tech Stack

### Language

* Python 3.14+

### Libraries

| Library    | Version  | Purpose                                |
| ---------- | -------- | -------------------------------------- |
| openpyxl   | >= 3.1.5 | Read and process Excel (.xlsx) files   |
| et-xmlfile | 2.0.0    | Dependency used internally by openpyxl |

### Project Structure

```text
project-root/
│
├── docs/
│   ├── report_xlsx/
│   │   └── skylark_report.xlsx
│   └── template.txt
│
├── main.py
├── pyproject.toml
└── README.md
```

---

## Build and Run

### Prerequisites

* Python 3.14 or later
* pip

### Install Dependencies

Using pip:

```bash
pip install openpyxl>=3.1.5
```

Or install from the project configuration:

```bash
pip install .
```

### Prepare Input File

Place the Excel report file at:

```text
docs/report_xlsx/skylark_report.xlsx
```

### Run Application

```bash
python main.py
```

### Output

After execution:

1. A report file will be generated at:

```text
docs/template.txt
```

2. The generated report will be automatically opened using the default text editor on Windows.

### Example Workflow

```text
Excel Workbook
      ↓
Read Project Sheets
      ↓
Extract Status & Issues
      ↓
Generate Report Content
      ↓
Write template.txt
      ↓
Open Report File
```
