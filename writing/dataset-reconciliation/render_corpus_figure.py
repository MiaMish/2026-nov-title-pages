#!/usr/bin/env python3
"""Render the manuscript's date chart from explicit current dataset memberships."""
import csv
import os
import tempfile
from collections import Counter
from pathlib import Path

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'euclid-manuscript-matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

def render():
    with (ROOT / 'dataset/data/annotations.csv').open(newline='', encoding='utf-8') as f:
        members = {r['item_id'] for r in csv.DictReader(f)
                   if r['category_id'] == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    with (ROOT / 'dataset/data/items.csv').open(newline='', encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f) if r['item_id'] in members]
    groups = ['Elements', 'other mathematical book']
    bins = list(range(1475, 1701, 25))
    counts = {g: Counter((int(r['year_start']) // 25) * 25 for r in rows
                         if r['bibliographic_category'] == g) for g in groups}
    assert sum(sum(c.values()) for c in counts.values()) == len(members)
    labels = [f'{max(b, 1482)}–{min(b + 24, 1705)}' for b in bins]
    elements = [counts[groups[0]][b] for b in bins]
    other = [counts[groups[1]][b] for b in bins]
    fig, ax = plt.subplots(figsize=(10.5, 5.3), layout='constrained')
    ax.bar(labels, elements, label=f'Elements (n={sum(elements)})', color='#b85627')
    ax.bar(labels, other, bottom=elements, label=f'Other mathematics (n={sum(other)})', color='#b9bdc2')
    for i, (a, b) in enumerate(zip(elements, other)):
        ax.text(i, a+b+2, str(a+b), ha='center', va='bottom', fontsize=9)
    ax.set_ylabel('Bibliographic comparison items')
    ax.set_xlabel('Printing-date interval (year_start)')
    ax.set_ylim(0, max(a+b for a,b in zip(elements, other)) * 1.22)
    ax.tick_params(axis='x', rotation=40, labelsize=9)
    ax.spines[['top','right']].set_visible(False)
    ax.yaxis.grid(True, alpha=.2)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc='upper left')
    target = ROOT / 'writing/working-draft/images/corpus_dist_by_quarter_century.png'
    fig.savefig(target, dpi=300)
    plt.close(fig)
    print(f'{target}: {sum(elements)} Elements + {sum(other)} other = {len(members)} items')

if __name__ == '__main__':
    render()
