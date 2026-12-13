# AI305 • Saudi used cars

Open Untitled-5.ipynb to review the saved outputs. Keep it beside app.py, smoke.py and data/. The ZIP includes the original data files, results and three fitted pipelines. The notebook overwrites the models and result tables when rerun.

## Reproduce the experiment

Use Python 3.12 in a fresh environment.
Windows (PowerShell):

```sh
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r notebook.txt
jupyter lab Untitled-5.ipynb
```

Git Bash:

```sh
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r notebook.txt
jupyter lab Untitled-5.ipynb
```

Select Restart Kernel and Run All Cells. The bundled CSV files allow offline training once packages are installed. KaggleHub is only used if the cleaned file is absent. The grids are deliberately small. Fitting all 15 searches can take several minutes.

## Try the API

Run sh docker-test.sh with Docker running and port 5001 available. This builds and tests the container, prints and saves the logs, then removes the test container.

For a local session, run:

```sh
docker build -t ai305-cars .
docker run --rm -p 127.0.0.1:5001:5000 ai305-cars
```

Run python smoke.py in a second terminal. Its example shows the exact field names for POST /predict_price and POST /predict_class. Do not supply the requested class as a predictor. The Flask development server is for local demonstrations.

## Scope

The notebook covers the technical experiments and in-process endpoint checks. Docker execution requires a Docker host. The report, signed pledge, team contributions, presentation and repository submission are separate course deliverables.

Data source — https://www.kaggle.com/datasets/turkibintalib/saudi-arabia-used-cars-dataset
