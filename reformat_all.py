import os
import re
import glob

# folders to target
target_folders = [
    "bagian-30-a-plus-setup-library",
    "bagian-30-setup-library",
    "bagian-31-ict-advanced-concepts",
    "bagian-32-trading-tools-setup",
    "bagian-33-live-case-studies",
    "bagian-34-prop-firm-mastery",
    "bagian-35-trading-plan-template",
    "bagian-36-psikologi-smc-lanjutan"
]

def format_callout(match, callout_type, default_title=""):
    title = match.group(1).strip(':').strip() if len(match.groups()) > 1 else default_title
    text = match.groups()[-1].strip()
    bq = "\n".join([f"> {line}" for line in text.split('\n')])
    
    if title:
        return f"> [{callout_type}] {title}\n{bq}"
    else:
        return f"> [{callout_type}]\n{bq}"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # 1. Remove breadcrumb nav
    content = re.sub(r'^\[Beranda\].*?\n+', '', content)
    
    # 2. Remove section name (Bagian XX — ...)
    content = re.sub(r'^Bagian \d+ [—\-].*?\n+', '', content, flags=re.MULTILINE)
    
    # 6. Remove boilerplate copyright
    content = re.sub(r'Materi ini (?:disusun ulang|dirangkum).*?(?=\n\n|$)', '', content, flags=re.DOTALL)
    
    # 7. Remove HTML nav links
    content = re.sub(r'\[.*?→\]\([^)]+\)', '', content)
    content = re.sub(r'\[←.*?\]\([^)]+\)', '', content)
    content = re.sub(r'\[Daftar Materi\]\([^)]+\)', '', content)
    content = re.sub(r'\[Beranda\]\([^)]+\)', '', content)
    
    # 3. Remove excess empty lines above H1
    content = re.sub(r'^\s*#\s+', '# ', content)
    
    # Split to deal with the first paragraph
    parts = content.split('\n\n')
    
    h1_idx = -1
    for idx, part in enumerate(parts):
        if part.startswith('# '):
            h1_idx = idx
            break
            
    if h1_idx != -1 and h1_idx + 1 < len(parts):
        first_p = parts[h1_idx + 1]
        # Ignore if it's already a callout, heading, image, list, or empty
        if first_p.strip() and not first_p.startswith('> [!info]') and not first_p.startswith('#') and not first_p.startswith('![[') and not first_p.startswith('- ') and not first_p.startswith('* '):
            bq = "\n".join([f"> {line}" for line in first_p.split('\n')])
            parts[h1_idx + 1] = f"> [!info] Ikhtisar\n{bq}"
            
    content = '\n\n'.join(parts)
    
    # 5. Move `**Catatan Amy:**` or `**Catatan Penting:**` to the bottom
    pesan_mentor_texts = []
    def extract_pesan(match):
        text = match.groups()[-1].strip()
        pesan_mentor_texts.append(text)
        return "" # remove from original place
        
    content = re.sub(r'\*\*(?:Catatan Amy|Catatan Penting|Catatan):\*\*\s*(.*?)(?=\n\n|\n#|$)', extract_pesan, content, flags=re.DOTALL)
    
    # 8-12. Other callouts
    content = re.sub(r'\*\*Feynman Analogy:\*\*\s*(.*?)(?=\n\n|\n#|$)', lambda m: format_callout(m, '!quote', 'Analogi'), content, flags=re.DOTALL)
    content = re.sub(r'\*\*(Penting|PERINGATAN KERAS|Peringatan Pemula):\*\*\s*(.*?)(?=\n\n|\n#|$)', lambda m: format_callout(m, '!warning'), content, flags=re.DOTALL)
    content = re.sub(r'\*\*(Ingat ini|Poin Kunci):\*\*\s*(.*?)(?=\n\n|\n#|$)', lambda m: format_callout(m, '!important'), content, flags=re.DOTALL)
    content = re.sub(r'\*\*(Mindset Shift|Prinsip[^*]*):\*\*\s*(.*?)(?=\n\n|\n#|$)', lambda m: format_callout(m, '!note'), content, flags=re.DOTALL)
    content = re.sub(r'\*\*(Tips Akurasi):\*\*\s*(.*?)(?=\n\n|\n#|$)', lambda m: format_callout(m, '!tip'), content, flags=re.DOTALL)

    # append Pesan Mentor
    if pesan_mentor_texts:
        if "> [!tip] Pesan Mentor" not in content:
            all_pesan = "\n\n".join(pesan_mentor_texts)
            bq = "\n".join([f"> {line}" for line in all_pesan.split('\n')])
            content = content.strip() + f"\n\n> [!tip] Pesan Mentor\n{bq}\n"
            
    # Cleanup empty sections
    content = re.sub(r'\n## Penutup\s*$', '', content)
    content = re.sub(r'\n## Catatan\s*$', '', content)
    
    # Cleanup trailing whitespace on empty lines
    content = re.sub(r' +\n', '\n', content)
    # Cleanup extra newlines (more than 2 consecutive newlines)
    content = re.sub(r'\n{3,}', '\n\n', content)
    content = content.strip() + '\n'

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

processed_count = 0
for folder in target_folders:
    if os.path.exists(folder):
        md_files = glob.glob(os.path.join(folder, '*.md'))
        for f in md_files:
            if process_file(f):
                processed_count += 1

print(f"Processed {processed_count} files.")
