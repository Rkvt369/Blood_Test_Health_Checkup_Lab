import glob
import os
import re

files = glob.glob('pages/*.html') + ['index.html']

for filepath in files:
    if not os.path.exists(filepath):
        continue
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # We want to replace width="40" height="40" in the SVG logo
    # The SVG logo is identifiable by: viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg"
    # Or simply:
    content = content.replace('width="40" height="40" viewBox="0 0 40 40"', 'width="32" height="32" viewBox="0 0 40 40"')
    
    # We also want to replace font-size: 1.5rem; for the VitaCore text
    # It looks like: style="font-family: 'Outfit', sans-serif; font-size: 1.5rem; font-weight: 800; color: var(--text-main); letter-spacing: -0.5px;">VitaCore</span>
    content = content.replace("font-size: 1.5rem;", "font-size: 1.25rem;")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Updated', filepath)
