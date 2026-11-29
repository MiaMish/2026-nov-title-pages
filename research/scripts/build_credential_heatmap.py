#!/usr/bin/env python3
"""Manuscript figure: definite credential types / assessed Elements by language."""
import csv
import hashlib
import json
import os
import tempfile
from collections import Counter
from pathlib import Path

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'euclid-credential-mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/credential-types'
INPUTS = ['dataset/data/items.csv', 'dataset/data/annotations.csv',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']
TYPES = [
    ('academic_educational', 'Academic /\neducational'),
    ('learned_society_academy', 'Learned / artistic\nsociety or academy'),
    ('religious_ecclesiastical', 'Religious /\necclesiastical'),
    ('court_household', 'Court / sovereign\nor elite household'),
    ('civic_public_administration', 'Civic / public\nadministration'),
    ('military_naval', 'Military /\nnaval'),
]


def read(path):
    with (ROOT / path).open(newline='') as f:
        return list(csv.DictReader(f))


def main():
    items = {r['item_id']: r for r in read(INPUTS[0])}
    annotations = read(INPUTS[1])
    values = {(r['item_id'], r['category_id']): r['value'] for r in annotations}
    active = {k for k in items if values.get((k, 'in_comparison_1482_1705')) == 'yes'}
    held = set(json.loads((ROOT / INPUTS[2]).read_text())['item_ids'])
    scope = {k for k in active if items[k]['bibliographic_category'] == 'Elements'}
    assessed = {k for k in scope if values.get((k, 'tp_institutional_credential')) in {'yes', 'no'}}
    positive = {k for k in scope if values.get((k, 'tp_institutional_credential')) == 'yes'}
    assert len(active) == 775 and len(scope) == 278 and not scope & held
    assert len(assessed) == 272 and len(positive) == 137
    language = {k: ', '.join(sorted(set(s.strip() for s in items[k]['languages'].split(',') if s.strip()))) for k in scope}
    denominators = Counter(language[k] for k in assessed)
    # Descending assessed population, alphabetical ties: keep small groups visible.
    languages = sorted(set(language.values()), key=lambda lang: (-denominators[lang], lang))
    counts = np.zeros((len(languages), len(TYPES)), dtype=int)
    rates = np.zeros_like(counts, dtype=float)
    rows = []
    for i, lang in enumerate(languages):
        ids = {k for k in scope if language[k] == lang}
        denominator = denominators[lang]
        assert denominator > 0
        for j, (cat, _) in enumerate(TYPES):
            yes = {k for k in ids if values.get((k, 'credential_type_' + cat)) == 'yes'}
            assert yes <= positive & assessed
            uncertain = sum(values.get((k, 'credential_type_' + cat)) == 'uncertain' for k in ids)
            counts[i, j] = len(yes)
            rates[i, j] = len(yes) / denominator
            rows.append(dict(language=lang, type_id=cat, yes=len(yes),
                             assessed_language_n=denominator, active_language_n=len(ids),
                             type_uncertain=uncertain,
                             percentage=f'{100*rates[i,j]:.6f}',
                             cell=f'{len(yes)} ({100*rates[i,j]:.1f}%)'))
    assert counts.sum(axis=0).tolist() == [62, 2, 63, 14, 13, 5]
    assert sum(denominators.values()) == 272
    spanish = languages.index('Spanish')
    assert counts[spanish].tolist() == [4, 0, 2, 2, 1, 3]
    assert denominators['Spanish'] == 7
    OUT.mkdir(parents=True, exist_ok=True)
    stem = 'elements_credential_types_by_language'
    with (OUT / (stem + '.csv')).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                         'svg.fonttype': 'none', 'axes.linewidth': 0.6})
    fig, ax = plt.subplots(figsize=(11.5, 7.4), facecolor='white')
    fig.subplots_adjust(left=0.235, right=0.88, top=0.85, bottom=0.17)
    cmap = plt.get_cmap('Blues')
    image = ax.imshow(rates, cmap=cmap, vmin=0, vmax=1, aspect='auto', interpolation='none')
    ax.set_xticks(range(len(TYPES)), [label for _, label in TYPES], fontsize=9)
    ax.xaxis.tick_top()
    ax.tick_params(axis='both', which='both', length=0, pad=10)
    ax.set_yticks(range(len(languages)),
                  [f'{lang.replace(", ", "–")} (n = {denominators[lang]})' for lang in languages],
                  fontsize=10)
    ax.set_xticks(np.arange(-.5, len(TYPES), 1), minor=True)
    ax.set_yticks(np.arange(-.5, len(languages), 1), minor=True)
    ax.grid(which='minor', color='white', linewidth=1.2)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for i in range(len(languages)):
        for j in range(len(TYPES)):
            rgb = cmap(rates[i, j])[:3]
            luminance = .2126*rgb[0] + .7152*rgb[1] + .0722*rgb[2]
            ax.text(j, i, f'{counts[i,j]} ({100*rates[i,j]:.1f}%)',
                    ha='center', va='center', fontsize=9,
                    color='white' if luminance < .49 else '#17212c')
    cax = fig.add_axes([0.905, 0.24, 0.015, 0.54])
    bar = fig.colorbar(image, cax=cax, ticks=np.arange(0, 1.01, .2), format=PercentFormatter(1, decimals=0))
    bar.set_label('Share of assessed title pages', labelpad=12, fontsize=9)
    bar.outline.set_visible(False)
    bar.ax.tick_params(labelsize=9, length=2, color='#707070')
    fig.text(.235, .965, 'Institutional credentials in Elements title pages', fontsize=13, weight='medium')
    fig.text(.012, .89, 'Language (assessed n)', fontsize=10)
    fig.text(.235, .103, 'Cells: title pages (% of assessed title pages in that language).', fontsize=9)
    fig.text(.235, .072, '272 assessed of 278 active Elements items; six unassessed items excluded.', fontsize=9)
    fig.text(.235, .041, 'Types overlap; uncertain type assignments are excluded from numerators.', fontsize=9)
    png = OUT / (stem + '.png')
    svg = OUT / (stem + '.svg')
    fig.savefig(png, dpi=600, facecolor='white')
    fig.savefig(svg, facecolor='white')
    fig.savefig(Path(tempfile.gettempdir()) / 'euclid-credential-heatmap-preview.png', dpi=140, facecolor='white')
    plt.close(fig)
    caption = ('Institutional credential types advertised on Elements title pages, by recorded language. '
               'Cells give the number of title pages with a definite positive type assignment and the percentage '
               'of assessed Elements title pages in that language; assessed language denominators are shown in '
               'parentheses beside row labels. The population contains 278 active Elements items, of which 272 '
               'have assessed institutional-credential presence; six unassessed items are excluded from all '
               'percentage denominators. Types are overlapping. Uncertain type assignments remain in the assessed '
               'denominators but are excluded from positive numerators; zero therefore means no definite positive '
               'assignment, not necessarily a resolved negative type reading. Reprints count separately and the fixed '
               'temporary holds are excluded. Multilingual combinations form separate rows. Language is bibliographic '
               'metadata rather than an independent audit of title-leaf language. The existing contributor measure '
               'includes advertised source authors and accompanying-work contributors as well as principal adapters. '
               'Agent type readings await author item-level review.\n')
    (OUT / (stem + '_caption.txt')).write_text(caption)
    provenance = dict(scope='278 active Elements items; 272 assessed; 137 credential-positive',
                      denominator='All yes/no institutional-credential assessments within each language; not only credential-positive items',
                      type_uncertainty='Excluded from yes numerators, retained in assessed-language denominators',
                      row_order='Descending assessed count; alphabetical ties',
                      color_scale='Linear, fixed 0–100 percent',
                      image_inches=[11.5, 7.4], png_dpi=600,
                      inputs_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS},
                      script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      output_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [png, svg]})
    (OUT / (stem + '_provenance.json')).write_text(json.dumps(provenance, indent=2) + '\n')
    print(png)
    print(svg)


if __name__ == '__main__':
    main()
