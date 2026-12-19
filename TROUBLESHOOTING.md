# Troubleshooting

Problems we hit while setting this project up on Windows, and the fixes.

## `jupyter` or `streamlit` is not recognized

The installer puts these in a Scripts folder that is not on PATH by default.
Instead of adding it to PATH, run the tools through Python:

    python -m streamlit run app.py
    python -m jupyter notebook analysis.ipynb

## `FileNotFoundError: dataset/StudentsPerformance.csv`

The terminal is in the wrong folder. The app looks for `dataset/` next to
`app.py`. Open File Explorer in the project folder, click the address bar,
type `powershell`, press Enter. The terminal then starts in the right place.

## The browser does not open by itself

Streamlit prints a Local URL but sometimes does not launch the browser.
Open a browser and go to `http://localhost:8501` manually.

## Install is slow or fails partway

The packages are about 400 MB. On a slow connection pip may time out and
retry - that is normal, let it finish. If it fails with a disk space error,
free space on the C: drive and run the install again.

## Python version

Tested on Python 3.14.2 on Windows 11. Everything installed without errors.
