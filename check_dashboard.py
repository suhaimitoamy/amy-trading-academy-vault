import os
import glob

vault_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"
dashboard_file = os.path.join(vault_dir, "🗺️ Dashboard Utama.md")

with open(dashboard_file, 'r', encoding='utf-8') as f:
    dashboard_content = f.read()

# Get all md files inside bagian-* folders
md_files = []
for root, dirs, files in os.walk(vault_dir):
    if '.obsidian' in root or '.git' in root or '.trash' in root:
        continue
    if 'bagian-' not in root:
        continue
    for file in files:
        if file.endswith('.md'):
            md_files.append(os.path.join(root, file))

missing = []
for file_path in md_files:
    filename = os.path.basename(file_path).replace('.md', '')
    # Check if the filename is mentioned in the dashboard content
    if filename not in dashboard_content:
        missing.append((file_path, filename))

missing.sort(key=lambda x: x[0])

print(f"Total MD files in 'bagian-*': {len(md_files)}")
print(f"Total missing in Dashboard: {len(missing)}")
for path, name in missing:
    print(f"Missing: {name} (in {os.path.basename(os.path.dirname(path))})")

