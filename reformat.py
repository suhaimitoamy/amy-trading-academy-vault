import os
import re

directories = [
    "bagian-08-session-dan-waktu",
    "bagian-09-entry-model",
    "bagian-10-xauusd-playbook",
    "bagian-11-advanced-ict",
    "bagian-12-risk-management",
    "bagian-13-psikologi-trading",
    "bagian-14-backtesting-dan-jurnal"
]

base_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Rule 3: Extract H1 and text
    match = re.search(r'^(# .*)$', content, flags=re.MULTILINE)
    if match:
        h1_line = match.group(1)
        h1_pos = match.start(1)
        # Everything before H1 might be breadcrumbs, section title, etc.
        # Everything after H1 is the content.
        after_h1 = content[h1_pos + len(h1_line):].lstrip('\n')
        content = h1_line + "\n\n" + after_h1
    else:
        # If no H1, just clean up
        content = content.lstrip()
        
    # Standardize spaces replacing literal \n> from previous bad script
    content = content.replace('\\n>', '')

    paragraphs = re.split(r'\n{2,}', content)
    
    new_paragraphs = []
    mentor_message = []
    
    h1_found = False
    first_paragraph_moved = False
    
    for p in paragraphs:
        p_stripped = p.strip()
        if not p_stripped:
            continue
            
        # Remove nav elements if they got here
        if p_stripped.startswith('[Beranda]') or 'index.html' in p_stripped and 'Bagian' in p_stripped:
            continue
        if re.match(r'^Bagian \d+ —', p_stripped):
            continue
        if p_stripped.startswith('Materi ini'):
            continue
        # Since text can wrap, just checking `[Daftar Materi]` is good
        if '[Daftar Materi]' in p_stripped:
            continue
        # Also clean up the broken ones
        if p_stripped.startswith('bahan Materi Trading Amy') or 'batch PDF ICT' in p_stripped:
            continue
        if p_stripped.startswith('(../daftar-materi.html)') or '[←' in p_stripped or '→]' in p_stripped:
            continue
            
        if p_stripped.startswith('# '):
            h1_found = True
            new_paragraphs.append(p_stripped)
            continue
            
        # Already processed first paragraph as ikhtisar?
        if h1_found and not first_paragraph_moved and not p_stripped.startswith('#'):
            if p_stripped.startswith('> [!info] Ikhtisar'):
                new_paragraphs.append(p_stripped)
                first_paragraph_moved = True
                continue
            elif not (p_stripped.startswith('![') or p_stripped.startswith('> ')):
                lines = p_stripped.split('\n')
                callout = ["> [!info] Ikhtisar"]
                for line in lines:
                    callout.append(f"> {line}")
                new_paragraphs.append('\n'.join(callout))
                first_paragraph_moved = True
                continue
                
        # Rule 5: Catatan Amy / Catatan Penting
        match = re.match(r'^(?:\*\*)?(Catatan Amy|Catatan Penting|Catatan|Pesan Mentor):(?:\*\*)?\s*(.*)', p_stripped, flags=re.DOTALL | re.IGNORECASE)
        if match:
            text = match.group(2).strip()
            lines = text.split('\n')
            callout = ["> [!tip] Pesan Mentor"]
            for line in lines:
                callout.append(f"> {line}")
            mentor_message.append('\n'.join(callout))
            continue
            
        if p_stripped.startswith('> [!tip] Pesan Mentor'):
            mentor_message.append(p_stripped)
            continue
            
        # Rules 8-12 mapping
        replacements = [
            (r'^(?:\*\*)?Feynman Analogy:(?:\*\*)?\s*(.*)', '> [!quote] Analogi'),
            (r'^(?:\*\*)?(Penting|PERINGATAN KERAS|Peringatan Pemula|Peringatan|Perhatian):(?:\*\*)?\s*(.*)', '> [!warning]'),
            (r'^(?:\*\*)?(Ingat ini|Poin Kunci|Konsep Penting|Kunci Penting):(?:\*\*)?\s*(.*)', '> [!important]'),
            (r'^(?:\*\*)?(Mindset Shift|Prinsip[a-zA-Z0-9 ]*):(?:\*\*)?\s*(.*)', '> [!note]'),
            (r'^(?:\*\*)?(Tips Akurasi|Tips):(?:\*\*)?\s*(.*)', '> [!tip]')
        ]
        
        replaced = False
        for pattern, replacement in replacements:
            match = re.match(pattern, p_stripped, flags=re.DOTALL | re.IGNORECASE)
            if match:
                text = match.group(2).strip()
                lines = text.split('\n')
                callout = [replacement]
                for line in lines:
                    callout.append(f"> {line}")
                new_paragraphs.append('\n'.join(callout))
                replaced = True
                break
                
        if not replaced:
            new_paragraphs.append(p_stripped)
            
    final_paragraphs = []
    for i, p in enumerate(new_paragraphs):
        # Remove empty Penutup
        if re.match(r'^##\s+(Penutup|Catatan)\s*$', p, re.IGNORECASE):
            if i == len(new_paragraphs) - 1:
                continue
        final_paragraphs.append(p)
            
    final_content = '\n\n'.join(final_paragraphs)
    
    if mentor_message:
        final_content += "\n\n" + "\n\n".join(mentor_message)
        
    final_content = final_content.strip() + "\n"
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(final_content)

for directory in directories:
    dir_path = os.path.join(base_dir, directory)
    if os.path.exists(dir_path):
        for filename in os.listdir(dir_path):
            if filename.endswith(".md"):
                process_file(os.path.join(dir_path, filename))

