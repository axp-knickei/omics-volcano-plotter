import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from adjustText import adjust_text
import random

# Load data, using the correct filename differential_expression.csv
df = pd.read_csv('differential_expression.csv').dropna()
df['nlog10'] = -np.log10(df.padj)

# picked1 and picked2 simulate user lists of genes to label by color
# We'll make these deterministic for the script, perhaps highlighting top significant genes.
# For now, keeping the original random behavior for demonstration, but note this could be changed.
picked1_symbols = df.nlargest(250, 'nlog10')['symbol'].tolist()
picked2_symbols = df.nlargest(300, 'nlog10')['symbol'].tolist()
picked2_symbols = [x for x in picked2_symbols if x not in picked1_symbols]


def map_color(row):
    log2FoldChange, symbol, nlog10 = row['log2FoldChange'], row['symbol'], row['nlog10']

    if abs(log2FoldChange) < 1 or nlog10 < 2:
        return 'nobody_cares'
    if symbol in picked1_symbols:
        return 'picked1'
    if symbol in picked2_symbols:
        return 'picked2'

    return 'i_care'

df['color'] = df.apply(map_color, axis=1)

# picked3 and picked4 simulate user lists of genes to label by shape
# Similarly, making these deterministic or subject to user definition
picked3_symbols = df.nlargest(250, 'nlog10')['symbol'].tolist()
picked4_symbols = df.nlargest(300, 'nlog10')['symbol'].tolist()
picked4_symbols = [x for x in picked4_symbols if x not in picked3_symbols]


def map_shape(symbol):
    if symbol in picked3_symbols:
        return 'picked3'
    if symbol in picked4_symbols:
        return 'picked4'

    return 'not_important'

df['shape'] = df['symbol'].apply(map_shape)


plt.figure(figsize=(6,6))

ax = sns.scatterplot(data=df, x='log2FoldChange', y='nlog10',
                    hue='color', hue_order=['nobody_cares', 'picked1', 'picked2', 'i_care'],
                    palette=['lightgrey', 'orange', 'purple', 'grey'],
                    style='shape', style_order=['picked3', 'picked4', 'not_important'],
                    size='baseMean', sizes=(40, 400))

ax.axhline(2, zorder=0, c='k', lw=2, ls='--')
ax.axvline(1, zorder=0, c='k', lw=2, ls='--')
ax.axvline(-1, zorder=0, c='k', lw=2, ls='--')

texts = []
for i in range(len(df)):
    if df.iloc[i].nlog10 > 5 and abs(df.iloc[i].log2FoldChange) > 2:
        texts.append(plt.text(x=df.iloc[i].log2FoldChange, y=df.iloc[i].nlog10, s=df.iloc[i].symbol,
                             fontsize=12, weight='bold'))

adjust_text(texts, arrowprops=dict(arrowstyle='-', color='k'))

plt.legend(loc=1, bbox_to_anchor=(1.4,1), frameon=False, prop={'weight':'bold'})

for axis in ['bottom', 'left']:
    ax.spines[axis].set_linewidth(2)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

ax.tick_params(width=2)

plt.xticks(size=12, weight='bold')
plt.yticks(size=12, weight='bold')

plt.xlabel("$log_{2}$ fold change", size=15)
plt.ylabel("-$log_{10}$ FDR", size=15)

plt.savefig('volcano.png', dpi=300, bbox_inches='tight', facecolor='white')

plt.show()
