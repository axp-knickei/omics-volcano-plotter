import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from adjustText import adjust_text
import argparse
import sys
import os

def parse_arguments():
    """Defines and parses command line arguments."""
    parser = argparse.ArgumentParser(description="Generate a high-quality Volcano Plot from differential expression data.")
    
    parser.add_argument('-i', '--input', type=str, default='differential_expression.csv',
                        help='Path to the input CSV file (default: differential_expression.csv)')
    parser.add_argument('-o', '--output', type=str, default='volcano.png',
                        help='Path to the output PNG file (default: volcano.png)')
    parser.add_argument('--lfc', type=float, default=1.0,
                        help='Log2 Fold Change threshold (absolute value, default: 1.0)')
    parser.add_argument('--pval', type=float, default=0.05,
                        help='Adjusted P-value threshold (default: 0.05)')
    parser.add_argument('--top_n', type=int, default=10,
                        help='Number of top significant genes to label (default: 10)')
    
    return parser.parse_args()

def load_data(filepath):
    """Loads CSV data and validates columns."""
    if not os.path.exists(filepath):
        print(f"Error: The file '{filepath}' was not found.")
        sys.exit(1)
        
    df = pd.read_csv(filepath)
    
    required_cols = ['symbol', 'log2FoldChange', 'padj', 'baseMean']
    if not all(col in df.columns for col in required_cols):
        print(f"Error: Input CSV must contain the following columns: {required_cols}")
        sys.exit(1)
        
    return df.dropna(subset=['padj', 'log2FoldChange'])

def process_data(df, lfc_thresh, pval_thresh):
    """Calculates nlog10 and assigns categories for coloring."""
    
    # Calculate negative log10 of adjusted p-value
    # Adding a small epsilon to avoid log(0) errors if padj is 0
    df['nlog10'] = -np.log10(df['padj'] + 1e-300)
    
    # Categorize genes
    def categorize(row):
        # Significant if |LFC| > threshold AND P-val < threshold
        if (abs(row['log2FoldChange']) > lfc_thresh) and (row['padj'] < pval_thresh):
            if row['log2FoldChange'] > 0:
                return 'Upregulated'
            else:
                return 'Downregulated'
        return 'Not Significant'

    df['category'] = df.apply(categorize, axis=1)
    return df

def plot_volcano(df, args):
    """Generates and saves the volcano plot."""
    
    plt.figure(figsize=(8, 8))
    
    # Convert p-val threshold to the log scale for plotting the line
    nlog10_thresh = -np.log10(args.pval)

    # Define colors
    palette = {
        'Upregulated': '#E04F5F',   # Red-ish
        'Downregulated': '#3685BC', # Blue-ish
        'Not Significant': 'lightgrey'
    }

    # Plot
    # We plot "Not Significant" first so they are in the background
    sns.scatterplot(
        data=df[df['category'] == 'Not Significant'],
        x='log2FoldChange', y='nlog10',
        color=palette['Not Significant'], alpha=0.5,
        size='baseMean', sizes=(20, 200), legend=False
    )
    
    # Plot significant points on top
    ax = sns.scatterplot(
        data=df[df['category'] != 'Not Significant'],
        x='log2FoldChange', y='nlog10',
        hue='category',
        palette=palette,
        size='baseMean', sizes=(20, 200),
        edgecolor='black', linewidth=0.5
    )

    # Add threshold lines
    ax.axhline(nlog10_thresh, zorder=0, c='k', lw=1, ls='--')
    ax.axvline(args.lfc, zorder=0, c='k', lw=1, ls='--')
    ax.axvline(-args.lfc, zorder=0, c='k', lw=1, ls='--')

    # Label top N genes (highest significance)
    # Filter for significant genes only first
    sig_genes = df[df['category'] != 'Not Significant']
    
    if not sig_genes.empty:
        top_genes = sig_genes.nlargest(args.top_n, 'nlog10')
        
        texts = []
        for _, row in top_genes.iterrows():
            texts.append(
                plt.text(
                    x=row['log2FoldChange'], 
                    y=row['nlog10'], 
                    s=row['symbol'],
                    fontsize=10, 
                    weight='bold'
                )
            )

        # Adjust text to avoid overlap
        print(f"Adjusting labels for top {args.top_n} genes...")
        adjust_text(texts, arrowprops=dict(arrowstyle='-', color='k', lw=0.5))
    else:
        print("No significant genes found to label.")

    # Styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.tick_params(width=2)
    
    plt.title(f"Volcano Plot (p < {args.pval}, |LFC| > {args.lfc})", fontsize=14)
    plt.xlabel("$log_{2}$ Fold Change", size=12)
    plt.ylabel("-$log_{10}$ Adjusted P-value", size=12)
    
    # Handle Legend
    plt.legend(frameon=False, loc='upper left', bbox_to_anchor=(1, 1))

    # Save
    plt.savefig(args.output, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"Success! Plot saved to {args.output}")

if __name__ == "__main__":
    args = parse_arguments()
    print("Loading data...")
    df = load_data(args.input)
    print("Processing data...")
    df = process_data(df, args.lfc, args.pval)
    print("Plotting...")
    plot_volcano(df, args)