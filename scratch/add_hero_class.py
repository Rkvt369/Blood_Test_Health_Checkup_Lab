import os
import re
import glob

directory = 'pages'
for filepath in glob.glob(os.path.join(directory, '*.html')):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    main_match = re.search(r'<main[^>]*>', content)
    if not main_match:
        continue
        
    main_end = main_match.end()
    
    section_match = re.search(r'<section\s+([^>]*class="([^"]*)"[^>]*)>', content[main_end:])
    if section_match:
        section_full = section_match.group(0)
        classes = section_match.group(2)
        
        if 'hero-section' not in classes:
            new_classes = 'hero-section ' + classes
            new_section = section_full.replace('class="' + classes + '"', 'class="' + new_classes + '"')
            
            new_content = content[:main_end] + content[main_end:].replace(section_full, new_section, 1)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print('Updated ' + filepath)
