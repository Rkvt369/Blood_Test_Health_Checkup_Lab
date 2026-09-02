import glob
import os

files = [
    r'pages\appointments.html',
    r'pages\book-test.html',
    r'pages\dashboard.html',
    r'pages\notifications.html',
    r'pages\profile.html',
    r'pages\reports.html',
    r'pages\upload-prescription.html'
]

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update the CSS for .dashboard-nav
    content = content.replace('''    .dashboard-nav {
      list-style: none;
      padding: 0;
      margin: 0;
      overflow-y: auto;
      flex: 1;
    }''', '''    .sidebar-scrollable {
      overflow-y: auto;
      flex: 1;
      padding-bottom: 20px;
    }
    .dashboard-nav {
      list-style: none;
      padding: 0;
      margin: 0;
    }''')
    
    # Also handle if it has different spacing
    if '.sidebar-scrollable' not in content:
        content = content.replace('overflow-y: auto;\n      flex: 1;\n', '')
        content = content.replace('overflow-y: auto;\r\n      flex: 1;\r\n', '')
        
        # Add the sidebar-scrollable class manually if needed
        css_insert = '''.sidebar-scrollable {
      overflow-y: auto;
      flex: 1;
      padding-bottom: 20px;
    }
    .dashboard-nav {'''
        if css_insert not in content:
            content = content.replace('.dashboard-nav {', css_insert)

    # 2. Wrap the sections in .sidebar-scrollable
    # We find the first <div class="nav-section-title">
    # and the <div class="mt-auto">
    
    start_str = '<div class="nav-section-title">Main</div>'
    end_str = '<div class="mt-auto">'
    
    if start_str in content and end_str in content:
        # Check if already wrapped
        if '<div class="sidebar-scrollable">' not in content:
            content = content.replace(start_str, '<div class="sidebar-scrollable">\n      ' + start_str)
            content = content.replace(end_str, '</div>\n      ' + end_str)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Updated ' + filepath)
