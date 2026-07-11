import os
import re

vault_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"
out_dir = os.path.join(vault_dir, "NotebookLM_Exports")

if not os.path.exists(out_dir):
    os.makedirs(out_dir)

def clean_obsidian_syntax(text):
    # Remove [[ and ]] but keep the display text
    # e.g., [[Order Block|OB]] -> OB, [[Fair Value Gap]] -> Fair Value Gap
    text = re.sub(r'\[\[(?:[^\]\|]+\|)?([^\]]+)\]\]', r'\1', text)
    # Remove ![[image.png]]
    text = re.sub(r'!\[\[.*?\]\]', '', text)
    # Remove markdown image links ![alt](path)
    text = re.sub(r'!\[.*?\]\(.*?\)', '', text)
    return text

def compile_book(book_name, folder_prefixes):
    content_lines = [f"# {book_name}\n\n"]
    
    # gather files
    md_files = []
    for root, dirs, files in os.walk(vault_dir):
        if '.obsidian' in root or '.git' in root or '.trash' in root or 'NotebookLM_Exports' in root:
            continue
            
        folder_name = os.path.basename(root)
        
        # Check if the folder matches any of the prefixes
        match = False
        for prefix in folder_prefixes:
            if folder_name.startswith(prefix):
                match = True
                break
                
        if not match:
            continue
            
        for file in files:
            if file.endswith('.md'):
                md_files.append((folder_name, os.path.join(root, file)))
                
    # Sort by folder name, then file name
    md_files.sort(key=lambda x: (x[0], os.path.basename(x[1])))
    
    current_folder = ""
    for folder, filepath in md_files:
        if folder != current_folder:
            folder_clean = folder.replace('bagian-', '').replace('-', ' ').title()
            content_lines.append(f"\n\n---\n# BAGIAN: {folder_clean}\n---\n\n")
            current_folder = folder
            
        filename = os.path.basename(filepath).replace('.md', '')
        content_lines.append(f"\n\n## {filename}\n\n")
        
        with open(filepath, 'r', encoding='utf-8') as f:
            raw_text = f.read()
            clean_text = clean_obsidian_syntax(raw_text)
            content_lines.append(clean_text)
            
    out_path = os.path.join(out_dir, f"{book_name}.md")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write("".join(content_lines))
    print(f"Created: {out_path} ({len(md_files)} files)")

# Book 1: Fundamentals (bagian-01 to bagian-12)
b1_prefixes = [f"bagian-{i:02d}" for i in range(1, 13)]
compile_book("Buku_1_ICT_Dasar_dan_Fondasi", b1_prefixes)

# Book 2: Masterclass & Entry (bagian-13 to bagian-29)
b2_prefixes = [f"bagian-{i:02d}" for i in range(13, 30)]
compile_book("Buku_2_Advanced_Entry_dan_Masterclass", b2_prefixes)

# Book 3: Playbooks, Advanced Concepts, Psychology (bagian-30 to bagian-36, plus Jurnal)
b3_prefixes = [f"bagian-{i:02d}" for i in range(30, 37)] + ["Jurnal Harian"]
compile_book("Buku_3_Playbook_Psikologi_dan_Jurnal", b3_prefixes)

print("Kompilasi selesai!")
