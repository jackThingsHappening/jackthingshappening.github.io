#!/usr/bin/env python3
import os
import re
import json
from pathlib import Path
from collections import defaultdict

events_dir = Path("./src/pages/chattanooga/events")
guide_map = {
    'music': 'live-music',
    'live-music': 'live-music',
    'live-events': 'live-music',
    'live-performance': 'performance-arts',
    'comedy': 'performance-arts',
    'theatre': 'performance-arts',
    'theater': 'performance-arts',
    'sports': 'live-sports',
    'outdoors': 'outdoors',
    'farm': 'outdoors',
    'museum': 'exhibits',
    'brewery': 'breweries-and-wineries',
    'food-drink': 'breweries-and-wineries',
    'food': 'restaurants-with-a-view',
}

def extract_frontmatter(file_path):
    with open(file_path, 'r') as f:
        content = f.read()
    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return None
    fm_text = match.group(1)
    fm = {}

    # Extract simple fields
    for line in fm_text.split('\n'):
        if ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip().strip('"\'')
            if key == 'tags':
                # Skip complex structures
                continue
            fm[key] = val

    # Parse tags separately
    tags_match = re.search(r'tags:\s*\[(.*?)\]', fm_text, re.DOTALL)
    if tags_match:
        tags_str = tags_match.group(1)
        tags = []
        for tag_item in re.findall(r'\{[^}]+\}', tags_str):
            type_match = re.search(r'type:\s*"([^"]+)"', tag_item)
            tag_match = re.search(r'tag:\s*"([^"]+)"', tag_item)
            if type_match and tag_match:
                tags.append({
                    'type': type_match.group(1),
                    'tag': tag_match.group(1)
                })
        fm['tags'] = tags

    return fm

stats = defaultdict(int)
suggestions = []

for file_path in sorted(events_dir.rglob("*.mdx")):
    if file_path.name.startswith('_'):
        continue

    fm = extract_frontmatter(file_path)
    if not fm:
        continue

    # Skip if relatedGuide already set
    if 'relatedGuide' in fm and fm['relatedGuide']:
        stats['has_relatedGuide'] += 1
        continue

    # Check for tag-based guide mapping
    tags = fm.get('tags', [])
    has_guide_tag = False
    guide_slug = None

    for tag in tags:
        if tag.get('type') == 'genre' and tag['tag'] in guide_map:
            has_guide_tag = True
            guide_slug = guide_map[tag['tag']]
            break

    if has_guide_tag:
        stats['auto_mapped_via_tags'] += 1
    else:
        stats['no_mapping'] += 1
        title = fm.get('title', 'Unknown')
        venue = fm.get('venue', '')
        suggestions.append({
            'file': str(file_path.relative_to('.')),
            'title': title,
            'venue': venue,
            'tags': tags,
            'note': 'No automatic guide mapping from tags'
        })

print(f"\n📊 Guide Mapping Statistics")
print(f"{'─' * 50}")
print(f"Already has relatedGuide: {stats['has_relatedGuide']}")
print(f"Auto-mapped via tags: {stats['auto_mapped_via_tags']}")
print(f"No mapping found: {stats['no_mapping']}")
print(f"{'─' * 50}")
print(f"Total: {sum(stats.values())}\n")

if suggestions and stats['no_mapping'] <= 20:
    print(f"Events without automatic guide mapping ({len(suggestions)}):\n")
    for i, s in enumerate(suggestions, 1):
        print(f"{i}. {s['title']}")
        print(f"   Venue: {s['venue']}")
        print(f"   File: {s['file']}")
        print()

elif stats['no_mapping'] > 20:
    print(f"Found {len(suggestions)} events without mapping (sample of 10):\n")
    for s in suggestions[:10]:
        print(f"• {s['title']} @ {s['venue']}")
    print(f"\nFull list saved to suggest_related_guides_full.json")

    with open('suggest_related_guides_full.json', 'w') as f:
        json.dump(suggestions, f, indent=2)
