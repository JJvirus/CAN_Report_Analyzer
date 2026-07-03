# CAN Report Analyzer - Project Roadmap

## Project Vision

Develop a professional desktop application for analyzing CAN logs exported from DBC files into Excel.

The application is **not** intended to be a generic Excel viewer. Its purpose is to provide an engineering-oriented interface for inspecting, searching, filtering, graphing and exporting CAN signal data from the **auxDBC** worksheet.

The long-term goal is to create a lightweight alternative to engineering tools such as CANape or Vehicle Spy for offline Excel-based CAN report analysis.

---

# Data Source

Input Format:

* Excel (.xlsx)

Only this worksheet will ever be loaded:

```
auxDBC
```

All other worksheets must be ignored.

---

# Current Architecture

```
Excel Report
        │
        ▼
ExcelLoader
        │
        ▼
SignalManager
   │      │      │
   │      │      │
 Search  Table  Graph
        │
        ▼
GUI
```

---

# Module Responsibilities

## ExcelLoader

Responsibilities

* Load only the auxDBC worksheet.
* Return a pandas DataFrame.
* Ignore every other worksheet.
* Perform no searching, filtering or plotting.

Status

✅ Completed

---

## SignalManager (Core Brain)

SignalManager is the central intelligence of the application.

Every module will obtain data through SignalManager.

Responsibilities

* Maintain the loaded dataset.
* Build an index of all signals.
* Detect the time column automatically.
* Extract engineering units from signal names.
* Provide intelligent signal searching.
* Return selected signals.
* Prepare data for graphs.
* Provide statistics.
* Support future export functionality.

Status

🟡 In Progress

---

## GraphManager

Responsibilities

* Plot selected signals.
* Support zoom and pan.
* Mouse wheel zoom.
* Crosshair cursor.
* Multiple graph tabs.
* Export graphs.

Status

⬜ Pending

---

## GUI

Responsibilities

* Display information only.
* Never process data directly.
* Communicate only with SignalManager.

Status

⬜ Pending

---

# Intelligent Search Goals

The search system should support:

* Exact matching
* Partial matching
* Token-based matching
* Alias matching
* Fuzzy matching (RapidFuzz)
* Ranked search results

Examples

Searching

```
volt
```

should return

* Battery Voltage
* Cell Voltage
* Pack Voltage

Searching

```
volatge
```

should still return

* Battery Voltage

Searching

```
remaining charge
```

should locate

* Remaining_time_to_FullCharge(minutes)

---

# Time Handling

The Date column contains full timestamps.

Internally the application should maintain:

* DateTime
* Date
* Time

For tables

Display the date only when it changes.

Example

```
23-Jun-2026

Time

11:03:12
11:03:13
11:03:14

------------------

24-Jun-2026

00:00:01
00:00:02
```

Graphs will always use the full DateTime information.

---

# Graph Requirements

Features

* Mouse wheel zoom
* Drag to pan
* Scroll bars
* Crosshair cursor
* Dynamic time scaling
* Multiple graph tabs
* Overlay multiple signals
* Export PNG/PDF

---

# Development Rules

1. ExcelLoader only loads data.
2. SignalManager is the only module that understands the dataset.
3. GUI contains no processing logic.
4. GraphManager only plots data.
5. Build backend first, GUI second.
6. Every module must have one clear responsibility.
7. Every phase must be tested before moving forward.

---

# Development Progress

✅ Project Structure

✅ ExcelLoader

🟡 Intelligent SignalManager

⬜ GraphManager

⬜ GUI

⬜ Export

⬜ Version 1.0 Release

---

# Future Ideas

* Favorites
* Recently Used Signals
* Save Graph Sessions
* AI-assisted Search
* DBC Direct Loading
* Live CAN Support
* Event Markers
* Fault Timeline
* Signal Comparison
* FFT Analysis
* Moving Average Filters

---

# Notes

This roadmap is the master reference for the project.

Whenever architecture changes or new features are planned, update this file before implementing the code.
