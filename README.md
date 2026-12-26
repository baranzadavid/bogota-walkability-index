# Bogotá Walkability Index

How walkable is a street once safety counts as much as pavement? This project scores each pedestrian segment from 0 to 1 using network supply, theft and road crashes.

It revisits the undergraduate thesis *Construcción de un índice de caminabilidad para Bogotá aplicado a la localidad de Teusaquillo* (2026), by **Julián Esteban Oliveros Amaya and David Stiven Baranza Medina**, Universidad Distrital Francisco José de Caldas. The code here is a new implementation in Python.

> **Status: in progress.** The method runs on a synthetic city. Real Bogotá layers are the next step.

## The index

`IC = A × (1 − R) × (1 − S)`

- **A:** segment length, as a proxy for pedestrian supply
- **R:** theft density
- **S:** pedestrian crash density

Each term is scaled to 0–1. The terms are multiplied because good pavements cannot make up for a dangerous street.

## What the review found

In the thesis, thefts and crashes were shared among planning units by population density. Two effects follow:

- **Risk is counted twice.** Theft and crash scores carry the same information.
- **The index mostly follows population density.** Across the six units of Teusaquillo the correlation is −0.98, and −0.83 without the Simón Bolívar park unit. Six points are few, so this is a warning and not proof.

![Population density against version 1 of the index](docs/v1_check.png)

## What version 2 changes

Version 2 counts events within 150 metres of each segment, using their location. On the synthetic city, the correlation between theft and crash scores drops from 1.00 to −0.36, and the two rankings barely agree (Spearman 0.21).

![Both versions on a synthetic city](docs/demo_comparison.png)

These demo figures describe invented data, not Bogotá.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows. On macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
python check_thesis.py        # checks version 1 with the published tables
python run_demo.py            # compares both versions
python -m pytest
```

## Limitations

- Segment length depends on how the network was digitised. It says nothing about pavement width or quality.
- Reported thefts miss those that nobody reports.
- The 150-metre radius is a choice and needs a sensitivity test.

## Next steps

1. Load the Bogotá layers listed in `data/README.md`.
2. Confirm which events have coordinates.
3. Test radii of 100, 150 and 250 metres.
4. Replace length with a better measure of supply.

Developed with AI assistance.
