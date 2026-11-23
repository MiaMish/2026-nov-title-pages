#!/usr/bin/env python3
"""Catalogue downloaded files and save source readings, entirely offline."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    # These are visual inspection decisions, not automated filename matches.
    records = [
        ('77RUJE', '77RUJE_leaf4.jp2', 'identified_title_leaf',
         'https://archive.org/details/gri_33125001119094/page/n4/mode/1up',
         'Engraved title names Marolois, The Hague, Hondius and 1614. The visible leaf is French, although retained metadata says Latin; no silent metadata correction. Leaf 24 is a later section heading.'),
        ('V3JZK3', 'V3JZK3.jpg', 'identified_title_leaf',
         'https://www.nuernberg.museum/projects/show/425-unnderweissung-der-proportzion',
         'Title names Erhart Schon, Norenmberg and 1538. Museum identifies Stadtbibliothek Nürnberg, an:Will II 127. 4°, photograph Theo Noll, 2015. One Gothic word remains explicitly uncertain in the new reading. Downloaded through browser after direct HTTP requests failed.'),
        ('N000JX', 'N000JX_leaf2.jp2', 'title_leaf_catalogue_dated',
         'https://archive.org/details/bub_gb_7FrFC_vNDf8C/page/n2/mode/1up',
         'Title and Ciruelo attribution agree. The downloaded metadata dates the volume 1516; this leaf has no printed date or imprint. Exact printing still needs a colophon check. Leaf 4 is prefatory prose, not the title.'),
        ('bib-14', 'bib-14_leaf5.jp2', 'title_leaf_catalogue_dated',
         'https://archive.org/details/summadearithmeti00paci/page/n5/mode/1up',
         'Printed contents-title identifies Summa de Arithmetica Geometria Proportioni e Proportionalita. Catalogue dates the volume 1494; no date is printed on this leaf. Visible wording is Italian although retained language metadata says Latin. Existing released transcription covers only the heading, not the extensive contents below it. No complete transcription claimed.'),
        ('Paris_1534a', 'Paris_1534a_google.jpg', 'identified_title_leaf',
         'https://books.google.com/books?id=175Y7ym3ricC',
         'Vogelin, Elementale geometricum; Paris, Christian Wechel, 1534 visible. Low-resolution image supports identification, not exhaustive diplomatic checking. This does not verify the separate Sacrobosco item Paris_1534, whose recorded link points to the same book.'),
        ('Paris_1682', 'Paris_1682_google.jpg', 'identified_title_leaf',
         'https://books.google.com/books?id=N_93zzmDiRYC',
         'Dechalles, Les Elemens, Nouvelle edition; Paris, Estienne Michallet, 1682 visible. Extensive handwritten additions obscure some printing. The existing author-verified text remains the text source; no new absence claims.'),
        ('XHZ2XV', 'XHZ2XV_google.jpg', 'identified_title_leaf',
         'https://books.google.com/books?id=O71pAAAAcAAJ',
         'Psellus, Arithmetica musica et geometria, with Procli Sphaera, Elie Vinet; Tournon, Claude Michel, 1592 visible. Existing released text appends an English translation rather than the printed Tournon imprint; a new diplomatic transcription was not undertaken.'),
        ('bib-232', 'bib-232_google.jpg', 'identified_title_leaf',
         'https://books.google.com/books?id=9hJaAAAAcAAJ',
         'Rudimenta arithmetices, Iohannes Vuolphius Hersbrugiensis, 1527 visible. Printing place and printer are not present on the leaf and remain catalogue-derived. Low-resolution image; no full diplomatic review.'),
        ('MorisS-21-4', 'MorisS-21-4_leaf0.jp2', 'rejected_wrong_work',
         'https://archive.org/details/bub_gb_yKNvuZphg-8C/page/n0/mode/1up',
         'Downloaded leaf is Questions inouyes / recreation des scavans, not the selected Traité des mouvemens et de la cheute des corps pesans. Matching author and year do not resolve the gap; no other bound leaves were downloaded or accepted.'),
    ]
    texts = {
        '77RUJE': 'PERSPECTIVE\ncontenant\nla THEORIE, et\nPRACTICQVE,\nd’icelle.\npar Sam. Marolois.\n\nà la HAYE, chez\nHENR. HONDIUS\n1614.\n',
        'V3JZK3': 'Unnderweissung der\nproportzion vnnd stellung der possen /\nliegent vnd stehent ab gestolen wie man das vor augen sicht\nin dempuchlein durch Erhart schon vonn Norenmberg\nfur die [Jungenn?] gesellenn vnnd Jungen zu vnnterrichtung\ndie zu der Kunst lieb thragenn vnd\nin denn truck gepracht. 1538.\n',
    }
    text_dir = HERE / 'transcriptions'
    text_dir.mkdir(exist_ok=True)
    for key, text in texts.items():
        (text_dir / (key + '.txt')).write_text(text)
    reviewed = []
    for key, filename, status, url, note in records:
        path = HERE / 'new-images' / filename
        assert path.is_file(), filename
        text_path = text_dir / (key + '.txt')
        reviewed.append(dict(item_id=key, image_path='new-images/' + filename,
                             image_sha256=sha(path), status=status, source_url=url,
                             transcription_path='transcriptions/' + key + '.txt' if key in texts else '',
                             transcription_sha256=sha(text_path) if key in texts else '', notes=note))
    report = {
        'date': '2026-11-23',
        'scope': 'Offline completion of downloads already obtained before the author stopped further searching.',
        'integration': 'Source supplement only. Frozen release inputs, tables, classifications, memberships and manuscript are unchanged.',
        'method': 'Own downloaded images visually inspected. New readings normalize long s and lineation, exclude ownership marks and monograms; Gothic uncertainty is bracketed. No independent second-reader proofread.',
        'rights': 'All downloaded images remain local-only and Git-ignored. No new matching-copy redistribution clearance is inferred.',
        'items': reviewed,
    }
    (HERE / 'download-review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    selected = {r['image_path']: r for r in reviewed}
    paths = sorted((HERE / 'new-images').iterdir())
    with (HERE / 'download-inventory.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['path', 'sha256', 'bytes', 'item_id', 'disposition'])
        writer.writeheader()
        for path in paths:
            relative = path.relative_to(HERE).as_posix()
            row = selected.get(relative, {})
            writer.writerow(dict(path=relative, sha256=sha(path), bytes=path.stat().st_size,
                                 item_id=row.get('item_id', path.name.split('_leaf')[0]),
                                 disposition=row.get('status', 'nonselected_opening_or_section_leaf')))
    print(f'Catalogued {len(paths)} downloaded images: 6 identified title leaves, 2 catalogue-dated title candidates, 1 wrong-work leaf, 10 other nonselected leaves. Saved {len(texts)} new readings; frozen dataset unchanged.')


if __name__ == '__main__':
    main()
