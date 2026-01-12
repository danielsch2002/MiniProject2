# MiniProject2 - Finger Movement ERP Analysis

This project calculates the ERP from ECoG brain signals recorded during finger movements.

## Project Structure
* `fingers_erp.py`: Contains the calc_mean_erp function.
* `main.py`: The entry point that imports the function and executes the analysis.
* `brain_data_channel_one.csv`: Raw brain signal data.
* `events_file_ordered.csv`: Finger movement timestamps and labels.

## Methodology
The script extracts a specific window for every finger movement:
* **Pre-event:** 200 ms
* **Event start:** 1 ms
* **Post-event:** 1000 ms
* **Total length:** 1201 indices

Trials are grouped by per finger and averaged to produce a representative brain response for each finger.

## How to Run
Ensure all CSV files are in the project directory and run the following:
```bash
python main.py
