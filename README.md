# Volcano Plot Generation Tool

## Project Overview

This repository provides a Python-based solution for generating high-quality volcano plots from differential expression data. Volcano plots are a widely used visualization in bioinformatics to identify genes that are significantly differentially expressed between two conditions, combining fold-change and statistical significance.

## Features

-   **Automated Plot Generation**: Generates publication-ready volcano plots from structured input data.
-   **Customizable Gene Labeling**: Supports highlighting and labeling specific genes based on user-defined criteria for fold-change and statistical significance (adjusted p-value).
-   **Dependency Management**: Utilizes a `requirements.txt` file for straightforward environment setup.
-   **Jupyter Notebook Integration**: Includes an accompanying Jupyter notebook (`high_quality_volcano_plots.ipynb`) for interactive data exploration and plot customization.

## Installation

To set up the project environment, ensure you have Python 3.8+ installed. It is recommended to use a virtual environment.

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/YOUR_USERNAME/volcano_plot_py.git
    cd volcano_plot_py
    ```
    (Note: Replace `YOUR_USERNAME` with your actual GitHub username and adjust the repository name if different.)

2.  **Create and activate a virtual environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

The primary script for generating the volcano plot is `make_volcano_plot.py`.

1.  **Prepare your data**:
    Ensure your differential expression data is in a CSV format named `differential_expression.csv`. You can use the provided `data_template.csv` as a starting point. The file should contain the following columns:

    | Column Header | Description | Required? |
    | :--- | :--- | :--- |
    | `""` (Index) | Unique gene identifier (e.g., Ensembl ID). First column. | Yes |
    | `baseMean` | Mean expression level. Used to determine the size of the points. | Yes |
    | `log2FoldChange` | Log2 fold change between conditions. Mapped to the X-axis. | Yes |
    | `padj` | Adjusted p-value. Transformed to `-log10(padj)` for the Y-axis. | Yes |
    | `symbol` | Gene symbol or name. Used for labeling and identification. | Yes |
    | `lfcSE` | Log fold change standard error. | Optional |
    | `stat` | Wald statistic. | Optional |
    | `pvalue` | Raw p-value. | Optional |

2.  **Run the script**:
    ```bash
    python make_volcano_plot.py
    ```
    This will generate `volcano.png` in the project directory.

3.  **Jupyter Notebook**: For interactive analysis and further customization, open the provided Jupyter notebook:
    ```bash
    jupyter notebook high_quality_volcano_plots.ipynb
    ```

## Output

The script `make_volcano_plot.py` produces a PNG image file named `volcano.png` which visually represents the differential expression analysis.

![Volcano Plot](volcano.png)

## Attribution

This project is inspired by and derived from the excellent work of Mark (mousepixels). Special thanks for his valuable contributions to the bioinformatics community.

-   **Original Notebook**: [high_quality_volcano_plots.ipynb on GitHub](https://github.com/mousepixels/sanbomics_scripts/blob/main/high_quality_volcano_plots.ipynb)
-   **Tutorial Video**: [Volcano Plot in Python Tutorial by mousepixels](https://www.youtube.com/watch?v=-OqyN95h1V8)

## Dependencies

The project relies on the following Python libraries:
- `pandas`
- `seaborn`
- `matplotlib`
- `numpy`
- `adjustText`

These are listed in `requirements.txt` and will be installed during the setup process.
