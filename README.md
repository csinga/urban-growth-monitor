# Where did the built-up area expand?

Compare two urban footprints and separate small gaps filled inside the city from construction at its edges and isolated development.

![Earlier footprint, later footprint and growth pattern](growth.svg)

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python growth.py
python growth.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](growth.py) · [Tests](test_growth.py)

## How it works

Rows use 1 for built, 0 for open and ? for unknown. Each newly built pixel looks at its eight neighbors in the earlier image. At least half built means infill (I). Fewer than half but at least one means edge growth (E). No built neighbors means a separate settlement (S). Missing neighbors within the extent mark the classification uncertain. B means retained development, L means loss and a dot means stable open space.

## Interpretation and limits

This is a demonstration of a neighborhood rule inspired by urban mapping in Kinshasa. Pixel size, edge truncation and classification error affect these categories. The example uses synthetic grids.

Author · Cedric Singa
