# VUB training
Example trame application for VUB training

## Get started
You must grab a vtk mrml wheel here: https://github.com/KitwareMedical/trame-slicer?tab=readme-ov-file#downloading-the-latest-wheels
Setup:
```bash
uv sync --all-extras --dev --python 3.10
uv pip install /path/to/vtk_mrml-9.4.0-cp310-cp310-manylinux_2_35_x86_64.whl # you need to install the VTK MRML wheel for you platform
```

Run the project:
```bash
uv run vub_training
```
