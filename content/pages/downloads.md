Everything the labs need is here: synthetic datasets, the Python scripts that do each lab, Excel workbooks with live formulas, and Word and PowerPoint templates. Download the whole kit as one zip file, or pick single files from the tables below. All data are invented for training.

## Set up Python on Windows (once, about 15 minutes)

1. Install Python 3.12 or newer from python.org. On the first installer screen, tick **Add python.exe to PATH**.
2. Unzip the kit to a short path such as `C:\dev\cardiovex-kit` (avoid OneDrive folders).
3. In Visual Studio Code, choose **File → Open Folder** and pick that folder, then open **Terminal → New Terminal**.
4. Create a private environment for the kit and install the packages:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell refuses to run the activation script, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

5. Rebuild everything and run all six labs:

```powershell
python run_all.py
```

Results, charts and spreadsheets appear in the `outputs` folder, one subfolder per lab. To run a single lab, for example the trial statistics: `python code/lab2_trial_statistics.py`.

## How the kit is organised

| Folder | What is in it |
|---|---|
| `data` | The synthetic datasets (comma-separated text files that Excel opens directly) |
| `generator` | `make_data.py`, which recreates every dataset from fixed random seeds |
| `code` | One script per lab, plus the scripts that build the workbooks and templates |
| `excel` | Starter workbook (yellow cells to fill in) and solution workbook |
| `templates` | Word and PowerPoint templates, and the model abstract |
