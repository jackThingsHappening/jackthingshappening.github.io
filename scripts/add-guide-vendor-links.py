#!/usr/bin/env python3
"""
Add internal event page links to guide pageItems where a vendor page exists.
Runs from the project root.
"""

import os
import re

GUIDES_DIR = "src/pages/chattanooga/guides"
EVENTS_DIR = "src/pages/chattanooga/events"

SKIP_DIRS = {
    "[slug]", "city", "page", "tag", "tags", "all-weekends",
    "this-week", "this-weekend", "this-month", "nearby", "festivals", "date",
}

def get_vendor_dirs():
    return {
        d for d in os.listdir(EVENTS_DIR)
        if os.path.isdir(os.path.join(EVENTS_DIR, d)) and d not in SKIP_DIRS
    }

def auto_slug(title):
    s = title.lower()
    s = re.sub(r"['’]s?\b", "", s)
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    s = re.sub(r"-+", "-", s)
    return s

# Titles that don't auto-match their vendor slug
MANUAL = {
    # live-music
    "The Woodshop Listening Room": "woodshop",
    "Puckett's": "pucketts-restaurant",
    "Hi-Fi Clyde's": "hifi-clydes",
    "Chattanooga River Market": "chattanooga-market",
    "Tivoli Theatre Foundation": "tivoli-theatre",
    "Barking Legs Theater": "barking-legs",
    # live-sports
    "UTC Mocs Football": "utc-mocs",
    "UTC Mocs Men's Basketball": "utc-mocs",
    "UTC Lady Mocs Basketball": "utc-mocs",
    # exhibits
    "Tennessee Aquarium": "acquarium",
    "Hunter Museum of American Art": "hunter-museum",
    "Songbirds Guitar & Pop Culture Museum": "songbirds",
    "Reflection Riding Arboretum & Nature Center": "reflection-riding",
    # performance-arts
    "Soldiers & Sailors Memorial Auditorium": "soldiers-and-sailors-auditorium",
    "Chattanooga Symphony & Opera": "chattanooga-symphony",
    "The Comedy Catch": "comedy-catch",
    # breweries
    "Oddstory Brewing": "oddstory",
    "Hutton & Smith Brewing": "hutton-smith",
    "Wanderlinger Brewing": "wanderlinger",
    "Chattanooga Brewing Company": "chattanooga-brewing",
    # outdoors (verb-prefixed titles)
    "Explore Ruby Falls Underground Waterfall": "ruby-falls",
    "Explore Reflection Riding Arboretum & Nature Center": "reflection-riding",
    "Visit a Wildlife Sanctuary at Reflection Riding": "reflection-riding",
    "Visit Flat Top Mountain Farm for Seasonal Pickings": "flat-top-mountain-farm",
}

def find_slug(title, vendor_dirs):
    if not title:
        return None
    if title in MANUAL:
        slug = MANUAL[title]
        return slug if slug in vendor_dirs else None
    slug = auto_slug(title)
    if slug in vendor_dirs:
        return slug
    # try without leading "the-"
    if slug.startswith("the-") and slug[4:] in vendor_dirs:
        return slug[4:]
    return None

def add_link_to_line(line, slug):
    """Append internal link inside the links array, after the last } and before ]."""
    idx = line.rfind("}]")
    if idx == -1:
        return line
    new_link = f', {{text: "Upcoming Events", link: "/chattanooga/events/{slug}/"}}'
    # idx points to the } that closes the last link object; insert after it
    return line[:idx + 1] + new_link + line[idx + 1:]

def process_guide(path, vendor_dirs):
    with open(path) as f:
        content = f.read()

    lines = content.split("\n")
    new_lines = []
    changes = []

    for line in lines:
        m = re.match(r"^\s+\{title:\s*\"([^\"]*)\",", line)
        if m:
            title = m.group(1)
            # skip if already has an internal events link
            if "/chattanooga/events/" not in line:
                slug = find_slug(title, vendor_dirs)
                if slug:
                    line = add_link_to_line(line, slug)
                    changes.append((title, slug))
        new_lines.append(line)

    if changes:
        with open(path, "w") as f:
            f.write("\n".join(new_lines))

    return changes

def main():
    vendor_dirs = get_vendor_dirs()
    total = 0

    for fname in sorted(os.listdir(GUIDES_DIR)):
        if not fname.endswith(".mdx"):
            continue
        path = os.path.join(GUIDES_DIR, fname)
        changes = process_guide(path, vendor_dirs)
        if changes:
            print(f"\n{fname}:")
            for title, slug in changes:
                print(f"  + '{title}' → /chattanooga/events/{slug}/")
            total += len(changes)

    print(f"\nDone. {total} links added.")

if __name__ == "__main__":
    main()
