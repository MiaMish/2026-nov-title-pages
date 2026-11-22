#!/usr/bin/env python3
"""Calculate proposed manuscript-number revisions from the frozen dataset; never edits the manuscript.

Run from the repository root: python3 writing/dataset-reconciliation/reconcile_numbers.py
Outputs belong to manuscript preparation, outside the Zenodo dataset.
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

WORK = Path(__file__).resolve().parent
ROOT = WORK.parents[1] / 'dataset'

def read(name):
    with (ROOT / 'data' / (name + '.csv')).open(newline='') as f:
        return list(csv.DictReader(f))

def normalized_metadata_value(value):
    """Collapse equivalent imported alternatives; preserve substantive ambiguity."""
    alternatives = {re.sub(r'\s+', '', part).replace('–', '-').replace('—', '-')
                    for part in value.split('|')}
    if len(alternatives) != 1:
        return None
    result = alternatives.pop()
    return result if result and '?' not in result else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manuscript', type=Path)
    parser.add_argument('--source-record', type=Path, default=WORK / 'inputs/manuscript_claim_source.json')
    parser.add_argument('--output-dir', type=Path, default=WORK)
    args = parser.parse_args()
    freeze_path = ROOT/'scripts/inputs/release_freeze.json'
    release = json.loads(freeze_path.read_text()) if freeze_path.exists() else {}
    calculation_status = ('Frozen '+release['version']+' calculation; proposed manuscript revision for author review') if release else 'PROVISIONAL: review continues; memberships and author choices not frozen'
    if args.manuscript:
        source_record = {'manuscript_path': 'writing/working-draft/main.tex',
                         'manuscript_sha256': hashlib.sha256(args.manuscript.read_bytes()).hexdigest(),
                         'inventory': 'Statistical claims and locations encoded explicitly in reconcile_manuscript_numbers.py; no manuscript editing or draft text required for reproduction.'}
        args.source_record.write_text(json.dumps(source_record, indent=2) + '\n')
    else:
        source_record = json.loads(args.source_record.read_text())
    items = {r['item_id']: r for r in read('items')}
    ann = {(r['item_id'], r['category_id']): r['value'] for r in read('annotations')}
    places = defaultdict(set)
    for r in read('item_places'):
        if r['relationship_type'] == 'printing_place': places[r['item_id']].add(r['place_id'])
    comparison = {k for k in items if ann.get((k, 'in_comparison_1482_1705')) == 'yes'}
    groups = {label: {k for k in comparison if items[k]['bibliographic_category'] == category}
              for label, category in [('Elements', 'Elements'), ('Other', 'other mathematical book')]}
    groups['Total'] = comparison
    rows, witnesses = [], {}
    def prose(value):
        return re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])', ' ', value)
    def row(line, claim, unit, pop, numerator=None, denominator=None, definition='', revision='', status=None, keys=None):
        cid = 'C' + str(len(rows) + 1).zfill(3)
        result = '' if numerator is None else str(numerator)
        if numerator is not None and denominator is not None:
            result = f'{numerator}/{denominator}' + (f' = {100*numerator/denominator:.1f}%' if denominator else '')
        rows.append(dict(claim_id=cid, manuscript_path=source_record['manuscript_path'], line=line, existing_claim=prose(claim),
                         counting_unit=unit, population=pop, supported_numerator='' if numerator is None else numerator,
                         supported_denominator='' if denominator is None else denominator, current_result=result,
                         category_definition_and_calculation=prose(definition), proposed_revision=prose(revision), status=status or calculation_status))
        if keys is not None: witnesses[cid] = sorted(keys)
    for line, claim in [(56,'219 printed editions before 1700'), (80,'261 Elements editions plus 551 other books, 1482–1705'), (103,'812 title pages: 261 Elements / 551 other; 11 cities and 12 languages')]:
        for label in ['Elements','Other','Total']:
            ks = {k for k in groups[label] if int(items[k]['year_start']) < 1700} if line == 56 else groups[label]
            row(line, claim + ' ['+label+']', 'bibliographic representative item', label+(' comparison representatives, 1482–1699' if line == 56 else ' comparison representatives, 1482–1705'), len(ks),
                definition='Count explicit in_comparison_1482_1705=yes, by corrected bibliographic_category; not all retained items or all accepted leaves.',
                revision='State the frozen representative population and period consistently; distinguish accepted title-leaf coverage. Do not describe every item as a visually examined title page.', keys=ks)
    starts = list(range(1475,1701,25))
    old = {'Elements':[6,10,16,39,16,39,36,37,46,16], 'Other':[7,19,23,69,56,83,165,72,48,9], 'Total':[13,29,39,108,72,122,201,109,94,25]}
    for label,line in [('Elements',111),('Other',112),('Total',114)]:
        for start,n in zip(starts,old[label]):
            ks = {k for k in groups[label] if start <= int(items[k]['year_start']) < start+25}
            row(line,f'{label}, {start}–{min(start+24,1705)}: {n} (displayed row percentage)', 'representative item',label+' comparison representatives',len(ks),len(groups[label]),
                'Use year_start (documented selected year); 25*(year_start//25); percentages within each row population.', 'Replace count and rounded row percentage; final bin ends in 1705.',keys=ks)
    for label,line,oldclaim in [('Elements',127,'59 cities / 10 languages / 261'),('Other',128,'79 cities / 7 languages / 551'),('Total',130,'104 cities / 10 languages / 812')]:
        ks=groups[label]
        for field in ['cities','languages']:
            values = set().union(*(places[k] for k in ks)) if field=='cities' else {v.strip() for k in ks for v in items[k]['languages'].split(',') if v.strip()}
            row(line,oldclaim+' ['+field+']','distinct normalized metadata '+field,label+' comparison representatives',len(values),definition='Distinct place_id for printing places; or comma-separated languages counted individually. These are bibliographic fields, not observed circulation or title-leaf language.',revision='Replace with explicit normalized-label count.',keys=ks)
    for fmt,oldn in [('Folio',53),('Quarto',61),('Sexto',5),('Octavo',104),('Duodecimo',30),('Octodecimo',1),('unknown',7)]:
        ks={k for k in groups['Elements'] if (items[k]['format'] or 'unknown')==fmt}
        row(143,f'{fmt}: {oldn} (displayed percentage)','representative item','Elements comparison representatives',len(ks),len(groups['Elements']),
            'Count explicit format labels; empty format is unknown and remains in table denominator.', 'Replace count and percentage. Missing format is not an inferred physical format.',keys=ks)
    pages = {r['item_id']: r for r in read('title_pages')}
    for state,n in sorted(Counter(pages[k]['source_comparison_status'] for k in groups['Elements']).items()):
        ks={k for k in groups['Elements'] if pages[k]['source_comparison_status']==state}
        row(160,'261 examined title pages; blank illustration and unavailable-image counts ['+state+']','representative item','Elements comparison representatives',n,len(groups['Elements']),
            'Count source_comparison_status; matched/corrected identifies image-based verification, author_verified_text identifies complete EiP text verification without a local image. No-local-image is missing verification, not historical absence.',
            'Replace illustration clause with these source-coverage counts, as chosen by the author; omit illustration counts.',keys=ks)
    for line,claim in [(162,'Each tagging was reviewed and polished by a human')]:
        row(line,claim,'annotation review role','release items and category-specific coverage',definition='The present 23-category readings are agent visual readings under author-approved definitions; source corrections and disputed boundaries have separately identified author/assistant decisions.',
            revision='Describe the actual agent, author and research-assistant roles. Do not claim that every present category assignment received independent human review.',status='review provenance supported')
    for line,claim in [(369,'70 of 97 adapters published exclusively in one city'),(386,'Comment: nearly 60% beyond one city; 3/34 profiles, 30/179 editions'),(396,'Single city: 90/120 adapters, 149/286 editions'),(398,'Single region: 10/120 adapters, 43/286 editions'),(401,'Single interregional route: 17/120 adapters, 64/286 editions'),(404,'Multi-region: 3/120 adapters, 30/286 editions')]:
        row(line,claim,'historical adapter/person profile and item','historical profile population; differs from current comparison population',definition='Historical person identity, grouping and regional boundaries are not established by current literal name strings or metadata links.',
            revision='Author chose literal metadata-profile printing-place distributions. Replace the historical person/region table with the separately calculated one-city/multi-city profile table below; no individual-person or regional count is substituted.',status='author-approved narrowing; replacement calculated separately')
    profiles=defaultdict(set)
    for r in read('item_persons'):
        if r['item_id'] in groups['Elements'] and r['adapter_profile_id']:
            profiles[r['adapter_profile_id']].add(r['item_id'])
    profile_places={p:set().union(*(places[k] for k in ks)) for p,ks in profiles.items()}
    for label,predicate in [('one city',lambda n:n==1),('several cities',lambda n:n>1)]:
        ps={p for p,v in profile_places.items() if predicate(len(v))}; ks=set().union(*(profiles[p] for p in ps)) if ps else set()
        row(369,'70 of 97 adapters; proposed literal-profile replacement ['+label+']','complete literal metadata author/editor profile','Profiles associated with Elements comparison representatives',len(ps),len(profiles),
            'Group complete adapter_profile_id, union printing place_id across associated items, then count one versus several distinct cities. Composite strings remain composite; no authority identity or regional inference.',
            'Replace person/region claims with explicitly labeled metadata-profile counts; associated item count='+str(len(ks))+'.',keys=ks)
    missing_profiles=groups['Elements']-set().union(*profiles.values()) if profiles else groups['Elements']
    row(369,'Missing profile coverage for proposed table','representative item','Elements comparison representatives',len(missing_profiles),len(groups['Elements']),
        'Items without any literal metadata adapter profile remain outside the profile denominator.', 'Report missing profile coverage separately; no anonymous profile is invented.',keys=missing_profiles)
    place_names={r['place_id']:r['preferred_name'] for r in read('places')}
    french={k for k in groups['Elements'] if 'French' in [v.strip() for v in items[k]['languages'].split(',')]}
    france={'Paris','Rouen','Lyon','Le Mans'}; abroad={'Amsterdam','Geneva','Lausanne','The Hague'}
    french_names={k:{place_names[p] for p in places[k]} for k in french}
    assert all(v and v <= france|abroad for v in french_names.values()),'French place audit needs an explicit new city decision'
    outside={k for k,v in french_names.items() if v & abroad}
    row(371,'Six of fifty French translations printed outside France [bibliographic-language population]','representative item','French-language Elements comparison representatives',len(outside),len(french),
        'French among comma-separated bibliographic languages; at least one printing city in Amsterdam/Geneva/Lausanne/The Hague. French cities: Paris/Rouen/Lyon/Le Mans. Multicity items counted once.',
        'Use French-language items rather than translations for this broad denominator; translation claims are counted separately below.',keys=outside)
    translated={k for k in french if ann.get((k,'tp_translation'))=='yes'}
    row(371,'Six of fifty French translations printed outside France [explicit transfer subset]','own title-leaf claim','French-language Elements items explicitly advertising translation',len(outside & translated),len(translated),
        'French bibliographic language AND tp_translation=yes; numerator additionally has one of the four outside-France printing cities. This is advertised transfer, not every actual translation.',
        'If calling the population translations, qualify it as explicit title-page translation claims and state this narrower denominator.',keys=outside & translated)
    witnesses['French_translation_coverage']={v:sorted(k for k in french if ann.get((k,'tp_translation'),'unassessed')==v) for v in ['yes','no','uncertain','unassessed']}
    recovered=json.loads((ROOT/'scripts/inputs/recovered/named_reference_citations.json').read_text())
    for name, data in recovered.items():
        row(436 if 'jesuit' in name.lower() else 373, name+': manuscript named-edition list','distinct cited item / citation key','explicit cited list, not corpus-wide lineage', data['distinct_item_count'],
            definition=f"Identifier crosswalk has {data['citation_count']} citation keys and {data['distinct_item_count']} distinct items. This does not establish the advertised role or textual descent.",
            revision='Use the deduplicated item count only after qualifying the claimed relationship; no corpus-wide genealogy inferred.',status='identifier count supported; role wording requires item-level check')
    dechales_1685={'London_1685a','Oxford_1685'}
    assert all(ann.get((k,'tp_translation'))=='yes' for k in dechales_1685)
    row(373,'Dechales rendered into English twice in 1685','distinct title-page witness advertising transfer','London_1685a and Oxford_1685',2,2,
        definition='London explicitly Done out of FRENCH; Oxford Written in French … done into English. Two title-page witnesses, not proof of two independent translation events.',
        revision='Two1685 title pages, from London and Oxford, advertise rendering Dechales from French into English.',status='supported distinct printed witnesses; no translation genealogy inferred',keys=dechales_1685)
    historical=[('Method/demonstration/order','claim_method_demonstration_order',460),('Correction/revision','claim_correction_revision_accuracy',462),('Practical utility/application','claim_utility_practice_application',464),('Translation/transfer','claim_translation_vernacularization_transfer',466),('Visual aids','claim_visual_material_aids',468),('Selection/abridgment','claim_selection_extraction_abridgment',470),('Ancient authority/restoration','claim_ancient_authority_restoration',472)]
    jgroups={label:{k for k in groups['Elements'] if ann.get((k,'jesuit_marked'))==val} for label,val in [('Jesuit-marked','yes'),('Other Elements','no')]}
    for label,cid,line in historical:
        rates=[]
        for group,ks in jgroups.items():
            assessed={k for k in ks if ann.get((k,cid)) in {'yes','no'}}; yes={k for k in assessed if ann[k,cid]=='yes'}
            row(line,label+' ['+group+']','representative item; historical lexical measure',group+' within Elements comparison representatives',len(yes),len(assessed),
                cid+' among jesuit_marked=yes/no; unknown group/feature values excluded. Historical recovered predicates, not verified semantic interpretations.',
                'Retain as a labeled historical lexical output; author chose reviewed categories as primary paper evidence. Use the separately defined reviewed comparison, without treating it as the same measure.',keys=yes)
            rates.append(100*len(yes)/len(assessed) if assessed else None)
        row(line,label+' percentage-point difference','difference of two assessed lexical rates','same two explicitly defined groups',definition='First group rate minus second group rate; each has its own feature denominator.',revision=('Historical lexical difference: '+str(round(rates[0]-rates[1],1))+' pp; retained separately from primary reviewed evidence') if None not in rates else 'No assessed comparison',status='historical lexical calculation; not primary reviewed evidence')
    for line,field,value in [(485,'elements_books','1-6,11-12'),(486,'format','Duodecimo')]:
        for group,ks in jgroups.items():
            assessed={k for k in ks if normalized_metadata_value(items[k][field]) is not None};yes={k for k in assessed if normalized_metadata_value(items[k][field])==value}
            row(line,'Books I–VI plus XI–XII' if field=='elements_books' else 'Duodecimo','representative item; metadata',group+' within Elements comparison representatives',len(yes),len(assessed),
                'Exact normalized metadata '+field+'='+value+'; known-field denominator. Whitespace/dash-equivalent pipe alternatives collapse to one value; empty or unresolved alternatives are excluded.',
                'Use known-field denominator and report missing coverage; book coverage is not inferred from title brevity.',keys=yes)
    semantic_jesuit={label:{k for k in groups['Elements'] if ann.get((k,'tp_jesuit_affiliation'))==value}
                    for label,value in [('Explicit Jesuit mention','yes'),('No explicit Jesuit mention','no')]}
    for cid,line in [('demonstration',460),('symbolic_method',460),('correction',462),('practical_application',464),('translation',466),('selection',470),('restoration_claim',472),('philological_method',472)]:
        compared=[]
        for label,ks in semantic_jesuit.items():
            values=Counter(ann.get((k,'tp_'+cid),'unassessed') for k in ks)
            yes={k for k in ks if ann.get((k,'tp_'+cid))=='yes'}
            row(line,'Reviewed Jesuit comparison alternative: '+cid+' ['+label+']','own identified title leaf',label+' within Elements comparison representatives',len(yes),values['yes']+values['no'],
                'Group by tp_jesuit_affiliation=yes/no, including any explicitly identified Jesuit role; no author identity inferred. Feature tp_'+cid+' uses its own yes+no denominator; uncertain='+str(values['uncertain'])+'; unassessed='+str(values['unassessed'])+'.',
                'Proposed reviewed-category replacement requires this narrower label; a demonstration or symbolic-method category does not reproduce the old broad method/order marker.',keys=yes)
            compared.append((len(yes),values['yes']+values['no']))
        if all(denominator for numerator,denominator in compared):
            difference=round(100*(compared[0][0]/compared[0][1]-compared[1][0]/compared[1][1]),1)
            row(line,'Reviewed Jesuit comparison difference: '+cid,'percentage points','Explicit Jesuit mention minus no explicit mention in Elements comparison',difference,
                definition='100*('+str(compared[0][0])+'/'+str(compared[0][1])+' - '+str(compared[1][0])+'/'+str(compared[1][1])+'); group and category definitions as preceding paired rows.',
                revision='Use this category-specific reviewed difference, with both assessed denominators; no substitution into the old broader lexical label.')
    for line,field,value in [(485,'elements_books','1-6,11-12'),(486,'format','Duodecimo')]:
        compared=[]
        for label,ks in semantic_jesuit.items():
            known={k for k in ks if normalized_metadata_value(items[k][field]) is not None}
            yes={k for k in known if normalized_metadata_value(items[k][field])==value}
            row(line,'Reviewed Jesuit metadata alternative: '+field+'='+value+' ['+label+']','representative item with known metadata',label+' within Elements comparison',len(yes),len(known),
                'Group uses tp_jesuit_affiliation=yes/no. Whitespace/dash-equivalent pipe alternatives collapse to one value. Known-field denominator; empty or unresolved metadata='+str(len(ks)-len(known))+'. Exact normalized metadata value, no new format or book-coverage inference.',
                'Replace historical group definition explicitly if using this reviewed alternative; show missing metadata.',keys=yes)
            compared.append((len(yes),len(known)))
        if all(n for y,n in compared):
            difference=round(100*(compared[0][0]/compared[0][1]-compared[1][0]/compared[1][1]),1)
            row(line,'Reviewed Jesuit metadata difference: '+field,'percentage points','Same two reviewed Jesuit groups with field-specific known denominators',difference,
                definition='100*('+str(compared[0][0])+'/'+str(compared[0][1])+' - '+str(compared[1][0])+'/'+str(compared[1][1])+').',revision='Use this explicitly defined reviewed-group comparison and the two preceding known-field rates.')
    witnesses['Jesuit_group_coverage']={v:sorted(k for k in groups['Elements'] if ann.get((k,'tp_jesuit_affiliation'),'unassessed')==v) for v in ['yes','no','uncertain','unassessed']}
    for language in ['Latin','French','English','Dutch','German','Italian']:
        ks={k for k in groups['Elements'] if language in [v.strip() for v in items[k]['languages'].split(',')]}
        vals=Counter(ann.get((k,'tp_jesuit_affiliation'),'unassessed') for k in ks)
        yes={k for k in ks if ann.get((k,'tp_jesuit_affiliation'))=='yes'}
        row(440,'COMMENTED Jesuit rate by language: '+language,'own identified title leaf',language+'-language Elements comparison representatives',len(yes),vals['yes']+vals['no'],
            'tp_jesuit_affiliation=yes/no within bibliographic-language subset; multilingual items can occur in multiple language subsets; uncertain='+str(vals['uncertain'])+'; unassessed='+str(vals['unassessed'])+'.',
            'Use explicit Jesuit mention rather than Jesuit authorship or institutional use.',keys=yes)
    strata=defaultdict(lambda:defaultdict(set))
    for k in groups['Elements']:
        languages={v.strip() for v in items[k]['languages'].split(',')}; vernacular=languages-{'Latin','Greek','Arabic'}
        label='Latin' if 'Latin' in languages and not vernacular else 'Vernacular' if vernacular and 'Latin' not in languages else None
        if label and len(places[k])==1 and ann.get((k,'tp_jesuit_affiliation')) in {'yes','no'}:
            strata[(items[k]['year_start'],next(iter(places[k])))][label].add(k)
    matched={stratum:v for stratum,v in strata.items() if len(v)==2}
    witnesses['same_year_city_jesuit_strata']=[{'year':year,'city':place_names[place],
        'groups':{label:{'items':sorted(values[label]),'yes':sum(ann[k,'tp_jesuit_affiliation']=='yes' for k in values[label]),'denominator':len(values[label])} for label in sorted(values)}}
        for (year,place),values in sorted(matched.items())]
    for label in ['Latin','Vernacular']:
        ks=set().union(*(v[label] for v in matched.values())) if matched else set()
        row(451,'Latin/vernacular Jesuit difference in same years and cities ['+label+']','assessed representative item in matched stratum','Single-city Elements items in exact year/city strata containing both language groups',sum(ann[k,'tp_jesuit_affiliation']=='yes' for k in ks),len(ks),
            'Exclude mixed Latin/vernacular language items and missing/uncertain affiliation; Greek/Latin counts as Latin. Exact shared year_start and sole printing city; enumerate each stratum in calculation evidence.',
            'Author chose removal of the controlled-advantage claim; retain descriptive language rates and the opposing directions/ties in exact matched strata.',keys=ks)
    periods=[(1482,1549),(1550,1599),(1600,1649),(1650,1705)]
    language_groups={language:{k for k in groups['Elements'] if language in [v.strip() for v in items[k]['languages'].split(',')]}
                     for language in ['Latin','French','English','Dutch','German','Italian']}
    for cid,line in [('restoration_claim',506),('philological_method',506),('brevity',525),('ease',525),('practical_application',544)]:
        for language,ks in language_groups.items():
            values=Counter(ann.get((k,'tp_'+cid),'unassessed') for k in ks);yes={k for k in ks if ann.get((k,'tp_'+cid))=='yes'}
            row(line,'Language-comparison evidence: '+cid+' ['+language+']','own identified title leaf',language+'-language Elements comparison representatives',len(yes),values['yes']+values['no'],
                'Bibliographic-language subset, not necessarily explicit translation claims. tp_'+cid+'; uncertain='+str(values['uncertain'])+'; missing review/source='+str(values['unassessed'])+'.',
                'Use observed corpus rates with coverage; no statement about all historical editions, causal change or ancient-source recovery follows from these counts.',keys=yes)
        for start,end in periods:
            for label in ['Latin','Vernacular']:
                ks=set()
                for k in groups['Elements']:
                    languages={v.strip() for v in items[k]['languages'].split(',')};vernacular=languages-{'Latin','Greek','Arabic'}
                    assigned='Latin' if 'Latin' in languages and not vernacular else 'Vernacular' if vernacular and 'Latin' not in languages else None
                    if assigned==label and start<=int(items[k]['year_start'])<=end:ks.add(k)
                values=Counter(ann.get((k,'tp_'+cid),'unassessed') for k in ks);yes={k for k in ks if ann.get((k,'tp_'+cid))=='yes'}
                row(line,'Language-period evidence: '+cid+' ['+label+', '+str(start)+'–'+str(end)+']','own identified title leaf',label+' Elements comparison representatives in stated period',len(yes),values['yes']+values['no'],
                    'Fixed bins1482–1549,1550–1599,1600–1649,1650–1705; year_start. Exclude mixed Latin/vernacular items. tp_'+cid+'; uncertain='+str(values['uncertain'])+'; missing review/source='+str(values['unassessed'])+'.',
                    'Assess the claimed direction against all periods and coverage; isolated endpoint differences do not establish a gradual trend.',keys=yes)
    for language in sorted({v.strip() for k in groups['Elements'] for v in items[k]['languages'].split(',')}):
        ks={k for k in groups['Elements'] if language in [v.strip() for v in items[k]['languages'].split(',')]}
        values=Counter(ann.get((k,'tp_institutional_credential'),'unassessed') for k in ks)
        yes={k for k in ks if ann.get((k,'tp_institutional_credential'))=='yes'}
        row(421,'Spanish translators in particular advertise institutions [broader credential rate: '+language+']','own title leaf','Elements comparison representatives with stated bibliographic language',len(yes),values['yes']+values['no'],
            'tp_institutional_credential is a broad contributor affiliation/office/credential category, not a count of administrative/military/maritime/commercial subtypes. Language does not establish contributor nationality. uncertain='+str(values['uncertain'])+'; unassessed='+str(values['unassessed'])+'.',
            'Author chose broad credential rates by language. Use this defined category alongside named Spanish examples; do not claim subtype prevalence from it.',keys=yes)
    for cid in ['euclid_named','translation','correction','restoration_claim','philological_method','addition','demonstration','brevity','selection','ease','general_benefit','practical_application','audience','institutional_audience','institutional_credential','jesuit_affiliation','symbolic_method']:
        for label in ['Elements','Other']:
            ks=groups[label];vals=Counter(ann.get((k,'tp_'+cid),'unassessed') for k in ks);yes={k for k in ks if ann.get((k,'tp_'+cid))=='yes'}
            row(173 if cid=='euclid_named' else 544,'Separate reviewed alternative: '+cid+' ['+label+']','own identified title leaf',label+' comparison representatives',vals['yes'],vals['yes']+vals['no'],
                f'approved-2 tp_{cid}; uncertain={vals["uncertain"]}; unassessed={vals["unassessed"]}. Assessed denominator is yes+no. Missing coverage is distinct from interpretive uncertainty.',
                'Defined measure for author review; this does not reproduce a broader historical marker. Report accepted-source coverage and interpretive uncertainty alongside the observed rate.',status='source-review calculation; final wording under author review',keys=yes)
    # Commented numerical notes remain distinguishable from rendered manuscript claims.
    for line,cid,claim in [(332,'claim_method_demonstration_order','113/261 = 43.3% versus 90/551 = 16.3%'),(334,'claim_translation_vernacularization_transfer','72/261 = 27.6% versus 47/551 = 8.5%'),(335,'claim_correction_revision_accuracy','63/261 = 24.1% versus 62/551 = 11.3%'),(336,'claim_augmentation_enrichment_composition','107/261 = 41.0% versus 156/551 = 28.3%'),(338,'claim_selection_extraction_abridgment','44/261 = 16.9% versus 39/551 = 7.1%'),(189,'claim_canonical_textual_identity','86.7% canonical identity'),(191,'euclid_or_elements','78 other mathematical books invoke Euclid or Elements')]:
        for label in ['Elements','Other']:
            ks=groups[label];assessed={k for k in ks if ann.get((k,cid)) in {'yes','no'}};yes={k for k in assessed if ann[k,cid]=='yes'}
            row(line,'COMMENTED historical note: '+claim+' ['+label+']','representative item; historical lexical measure',label+' comparison representatives',len(yes),len(assessed),cid+' under the recovered historical predicates; not a tp_ semantic result.', 'Keep as historical lexical evidence only if used; definition differs from approved-2 categories.',status='commented source note; current historical calculation',keys=yes)
    mediation=['claim_method_demonstration_order','claim_translation_vernacularization_transfer','claim_correction_revision_accuracy','claim_augmentation_enrichment_composition','claim_selection_extraction_abridgment']
    for threshold,line in [(1,351),(2,352)]:
        for label in ['Elements','Other']:
            ks=groups[label];assessed={k for k in ks if all(ann.get((k,c)) in {'yes','no'} for c in mediation)};yes={k for k in assessed if sum(ann[k,c]=='yes' for c in mediation)>=threshold}
            row(line,'COMMENTED: at least '+str(threshold)+' mediation markers','representative item; historical lexical measure',label+' comparison representatives',len(yes),len(assessed),'Complete cases across the five recovered lexical mediation predicates; threshold count.','Label as historical lexical combination; no combined semantic denominator is silently inferred.',keys=yes)
    for value,n,line in [('other_euclid_elements_reference',27,198),('mixed_mathematical_system',18,200),('euclidean_practical_geometry',18,202),('selected_euclidean_extract',5,204),('new_reformed_elements_like_geometry',4,206),('visual_spatial_arts',4,208),('applied_euclid_encyclopedic',1,210),('euclidean_corpus_beyond_elements',1,212)]:
        row(line,'COMMENTED eight-way heuristic: '+value+' = '+str(n),'historical representative reference item','historical 78-item reference subset',definition='Recovered provisional eight-way heuristic labels; not the approved overlapping 23-category scheme.',revision='Keep this commented heuristic outside the primary paper evidence, which the author chose to base on reviewed categories. Its historical outputs remain reproducible separately.',status='historical commented heuristic; not promoted')
    naming=Counter(ann.get((k,'tp_euclid_named'),'unassessed') for k in groups['Elements'])
    row(173,'Nearly every edition begins by naming Euclid, Elements or Geometry','own title leaf','Elements comparison representatives',naming['yes'],naming['yes']+naming['no'],
        definition='tp_euclid_named counts explicit name anywhere on the selected leaf, including author-approved iconographic labels. uncertain='+str(naming['uncertain'])+'; unassessed='+str(naming['unassessed'])+'. Generic geometry is not a Euclid name.',
        revision='Author chose: Euclid is explicitly named on the stated number of assessed Elements title leaves. Remove the opening-position and generic Geometry/Elements claim.',status='author-approved whole-leaf measure',keys={k for k in groups['Elements'] if ann.get((k,'tp_euclid_named'))=='yes'})

    case_specs=json.loads((WORK/'inputs/manuscript_case_claims.json').read_text())['cases']
    for spec in case_specs:
        ks=set(spec['item_ids']);assert ks<=items.keys()
        years=sorted({int(items[k]['year_start']) for k in ks})
        cities=sorted({place_names[p] for k in ks for p in places[k]})
        row(spec['line'],spec['existing_claim']+' [cited-set size]','distinct canonical cited item','Explicit case-specific subset, not a complete historical census',len(ks),
            definition='Deduplicate explicit IDs; year_start range='+str(years[0])+'–'+str(years[-1])+'; printing cities='+', '.join(cities)+'. Exact members retained in calculation evidence.',
            revision=spec['proposed_revision'],status=spec['assessment_scope'],keys=ks)
        row(spec['line'],spec['existing_claim']+' [cities]','distinct printing place','Same explicit case-specific item subset',len(cities),
            definition='Union normalized printing place_id across the enumerated cited items; no circulation or residence inference.',revision=spec['proposed_revision'],status=spec['assessment_scope'],keys=ks)
        if spec.get('category'):
            cid='tp_'+spec['category'];values=Counter(ann.get((k,cid),'unassessed') for k in ks);yes={k for k in ks if ann.get((k,cid))=='yes'}
            row(spec['line'],spec['existing_claim']+' [reviewed category]','own title leaf in cited subset','Explicit case-specific subset',len(yes),values['yes']+values['no'],
                cid+'; uncertain='+str(values['uncertain'])+'; unassessed='+str(values['unassessed'])+'. Jesuit category concerns any explicitly identified Jesuit, not necessarily the source author.',
                spec['proposed_revision'],status=spec['assessment_scope'],keys=yes)
        witnesses['case_'+spec['case']]={k:{'year':items[k]['year_start'],'source_status':pages[k]['source_comparison_status'],
            'transcription_sha256':hashlib.sha256((ROOT/pages[k]['transcription_path']).read_bytes()).hexdigest() if pages[k]['transcription_path'] else None} for k in sorted(ks)}
        if spec['case']=='LeTenneur62':
            text=(ROOT/pages['Paris_1640']['transcription_path']).read_text();assert '62' in text
            row(512,'Book X reduced to62 propositions','advertised propositions','Single Paris1640 selected title leaf',62,
                definition='Literal printed62 in the identified title transcription; not an internal count of book contents or a comparison with an inferred original proposition total.',
                revision='Retain62 as an advertised title-page claim.',status='supported own-leaf number',keys=ks)
    row(76,'Translated dozens of times and printed in more than two hundred editions','intentionally qualitative historical ballpark','External catalogue/reception context, distinct from the present corpus',
        definition='No exact translation-event numerator is defined: adaptation, version and new translation remain intentionally unresolved in this contextual phrase.',
        revision='Author retains dozens of times as a ballpark expression. Keep the catalogue attribution; do not present it as an output of tp_translation or the release census.',status='author-approved qualitative ballpark; not an exact dataset measure')
    row(103,'Edited by blank number of individuals','complete literal metadata author/editor profile','Profiles associated with Elements comparison representatives',len(profiles),
        definition='Count distinct complete adapter_profile_id; not fully disambiguated people. Missing-profile items='+str(len(missing_profiles))+'.',
        revision='Use literal metadata-profile count with its definition, as author chose; remove individual-person wording.',status='author-approved literal-profile replacement')
    completed_elements={k for k in groups['Elements'] if all(ann.get((k,'tp_'+cid),'unassessed')!='unassessed' for cid in ['euclid_named','symbolic_method','philological_method'])}
    row(562,'Mapping more than two hundred title pages','completed own title-leaf review','Elements comparison representatives',len(completed_elements),len(groups['Elements']),
        'Completed source readings, distinct from retained bibliographic representatives and missing-source records.',
        'Use the exact reviewed-leaf count and state coverage rather than implying every retained representative has an accepted leaf.',keys=completed_elements)
    overlap_case={'Rome_1679'}
    assert ann['Rome_1679','tp_restoration_claim']=='yes' and ann['Rome_1679','tp_demonstration']=='yes'
    row(533,'In some cases restorative and adaptive tendencies coexist','named own-leaf example','Borelli Rome1679, without a corpus-wide composite category',1,
        definition='Exact selected leaf advertises RESTITVTVS and nova firmiorique Methodo for proportions, with accompanying works demonstrated by a shorter method. Separate categories remain separate.',
        revision='Use Borelli1679 as a specific co-occurrence example; do not infer a count of generically restorative/adaptive editions.',status='supported named example',keys=overlap_case)
    row(61,'Three Dasypodius examples advertise institutional use','verified claim with explicit provenance','Strasbourg1566,1570 and1599 selected examples',3,3,
        definition='Two inspected own leaves (1566 school;1570 academy), plus independently read complete author-verified EiP text for1599. Verification sources remain distinct; all three now qualify for category-specific assessment.',
        revision='Use the three refined examples and their respective evidence; replace1570a citation with1570.',status='two own-image sources plus independently read author-verified1599 text',keys={'Strasbourg_1566','Strasbourg_1570','Strasbourg_1599'})

    out=args.output_dir;out.mkdir(parents=True, exist_ok=True)
    with (out/'claims.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    provenance={'status':calculation_status,'manuscript_sha256':source_record['manuscript_sha256'],'calculation_edits_manuscript':False,'manuscript_inventory_is_pre_edit':True,
                'data_sha256':{name:hashlib.sha256((ROOT/'data'/name).read_bytes()).hexdigest() for name in ['items.csv','annotations.csv','item_places.csv']},'claim_item_ids':witnesses}
    (out/'calculation_evidence.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n')
    print(f'Prepared {len(rows)} calculation rows; manuscript unchanged. {calculation_status}')

if __name__=='__main__':main()
