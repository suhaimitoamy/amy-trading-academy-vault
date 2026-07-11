import os
import re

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

# Find missing
missing_by_folder = {}
for file_path in md_files:
    filename = os.path.basename(file_path).replace('.md', '')
    if filename not in dashboard_content:
        folder = os.path.basename(os.path.dirname(file_path))
        if folder not in missing_by_folder:
            missing_by_folder[folder] = []
        missing_by_folder[folder].append(filename)

# Mapping folder to approximate Dashboard Heading
# We will find the ### Heading that mostly matches the folder name
# e.g. "bagian-08-session-dan-waktu" -> "Session Dan Waktu"

lines = dashboard_content.split('\n')
new_lines = []

def normalize_title(title):
    return re.sub(r'[^a-zA-Z0-9]', '', title).lower()

# Map the line numbers of headings
headings = {}
for i, line in enumerate(lines):
    if line.startswith('### '):
        title = line.replace('### ', '').strip()
        # Some titles have links like ### [[Order Block]] Masterclass
        title = title.replace('[', '').replace(']', '')
        headings[normalize_title(title)] = i

for folder, missing_files in missing_by_folder.items():
    folder_name_clean = '-'.join(folder.split('-')[1:]) # remove "bagian-XX-"
    folder_norm = normalize_title(folder_name_clean)
    
    target_idx = -1
    if folder_norm in headings:
        target_idx = headings[folder_norm]
    else:
        # try partial match
        for h_norm, idx in headings.items():
            if folder_norm in h_norm or h_norm in folder_norm:
                target_idx = idx
                break
    
    if target_idx == -1 and 'psikologi' in folder_norm:
        if normalize_title('Psikologi Trading') in headings:
            target_idx = headings[normalize_title('Psikologi Trading')]

    if target_idx != -1:
        # We need to insert after the last bullet of this section
        # Find the end of the section
        insert_idx = target_idx + 1
        while insert_idx < len(lines) and (lines[insert_idx].startswith('-') or lines[insert_idx].strip() == ''):
            if lines[insert_idx].startswith('###') or lines[insert_idx].startswith('##'):
                break
            insert_idx += 1
        
        # insert backwards so we don't mess up indices immediately, actually let's just append to a pending dict
        pass

# Better approach: We will parse the file into chunks, append to the right chunk, then join.
chunks = []
curr_chunk = []
curr_heading_norm = ""

for line in lines:
    if line.startswith('### '):
        chunks.append((curr_heading_norm, curr_chunk))
        curr_chunk = [line]
        title = line.replace('### ', '').strip().replace('[', '').replace(']', '')
        curr_heading_norm = normalize_title(title)
    elif line.startswith('## '):
        chunks.append((curr_heading_norm, curr_chunk))
        curr_chunk = [line]
        curr_heading_norm = "" # Don't append bullets to H2
    else:
        curr_chunk.append(line)
chunks.append((curr_heading_norm, curr_chunk))

# Now inject missing
for folder, missing_files in missing_by_folder.items():
    folder_name_clean = '-'.join(folder.split('-')[1:])
    folder_norm = normalize_title(folder_name_clean)
    
    target_heading = ""
    for h_norm, _ in chunks:
        if not h_norm: continue
        if folder_norm == h_norm or folder_norm in h_norm or h_norm in folder_norm:
            target_heading = h_norm
            break
            
    if not target_heading and 'psikologi' in folder_norm:
        target_heading = normalize_title('Psikologi Trading')

    if target_heading:
        # Find this chunk and append missing files
        for i, (h_norm, chunk) in enumerate(chunks):
            if h_norm == target_heading:
                # insert before the first empty line at the end of the chunk, or just at the end
                for filename in missing_files:
                    title_display = filename.title().replace('Vs', 'Vs.').replace('Ict', 'ICT')
                    new_bullet = f"- [[{filename}|{title_display}]]"
                    # insert at the end of bullet lists
                    inserted = False
                    for j in range(len(chunk)-1, -1, -1):
                        if chunk[j].startswith('- '):
                            chunk.insert(j+1, new_bullet)
                            inserted = True
                            break
                    if not inserted:
                        chunk.append(new_bullet)
                break
    else:
        print(f"Could not find section for {folder}. Appending to the very end.")
        chunks[-1][1].extend([f"- [[{filename}|{filename.title()}]]" for filename in missing_files])

# Sort the bullets inside each chunk
for i, (h_norm, chunk) in enumerate(chunks):
    bullets = [line for line in chunk if line.startswith('- ')]
    if bullets:
        bullets.sort()
        # replace the old bullets
        new_chunk = []
        b_idx = 0
        for line in chunk:
            if line.startswith('- '):
                new_chunk.append(bullets[b_idx])
                b_idx += 1
            else:
                new_chunk.append(line)
        chunks[i] = (h_norm, new_chunk)


final_lines = []
for h_norm, chunk in chunks:
    final_lines.extend(chunk)

with open(dashboard_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(final_lines))

print("Dashboard updated successfully.")
