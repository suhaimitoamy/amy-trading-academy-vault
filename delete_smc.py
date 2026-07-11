import os
import shutil

vault_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"
dashboard_file = os.path.join(vault_dir, "🗺️ Dashboard Utama.md")

# 1. Delete the inducement folder
inducement_folder = os.path.join(vault_dir, "bagian-20-idm-inducement-masterclass")
if os.path.exists(inducement_folder):
    shutil.rmtree(inducement_folder)
    print(f"Deleted folder: {inducement_folder}")

# 2. Find and delete files with CHoCH or Inducement in title
deleted_files = []
for root, dirs, files in os.walk(vault_dir):
    if '.obsidian' in root or '.git' in root or '.trash' in root:
        continue
    for file in files:
        if file.endswith('.md'):
            lower_file = file.lower()
            if 'choch' in lower_file or 'inducement' in lower_file or 'idm' in lower_file:
                # Be careful not to delete files containing 'idm' as part of another word, 
                # but 'idm' is usually isolated. Let's check boundaries.
                import re
                if 'choch' in lower_file or 'inducement' in lower_file or re.search(r'\bidm\b', lower_file):
                    file_path = os.path.join(root, file)
                    os.remove(file_path)
                    deleted_files.append(file)
                    print(f"Deleted file: {file}")

# 3. Clean up Dashboard Utama
if os.path.exists(dashboard_file):
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    new_lines = []
    skip_section = False
    for line in lines:
        # If the line is the heading for Inducement Masterclass, skip it and its bullets
        if line.startswith('### Idm Inducement Masterclass') or line.startswith('### Inducement') or line.startswith('### IDM'):
            skip_section = True
            continue
        
        # If we hit another heading (### or ##), stop skipping
        if skip_section and (line.startswith('### ') or line.startswith('## ')):
            skip_section = False
            
        if skip_section:
            continue
            
        # If line contains CHoCH or Inducement bullet link, remove it
        lower_line = line.lower()
        if 'choch' in lower_line or 'inducement' in lower_line or ' idm ' in lower_line or '|idm]]' in lower_line or '[[idm ' in lower_line:
            continue
            
        new_lines.append(line)
        
    with open(dashboard_file, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print("Dashboard Utama cleaned.")

