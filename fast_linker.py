import os
import re
from pathlib import Path
import time

start_time = time.time()
vault_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"
md_files = list(Path(vault_dir).rglob("*.md"))

topics = [file.stem for file in md_files]
topics = [t for t in topics if t]
topics.sort(key=len, reverse=True)

if not topics:
    print("No topics found.")
    exit(0)

def get_word_boundaries(topic):
    start = r'\b' if re.match(r'^\w', topic) else r'(?<!\w)'
    end = r'\b' if re.search(r'\w$', topic) else r'(?!\w)'
    return start, end

ignore_pattern = r'(?:\A---\r?\n[\s\S]*?\n---)|(```[\s\S]*?```|`[^`\n]*`|\[\[[^\]]*\]\]|!?\[[^\]]*\]\([^\)]*\)|\b(?:https?|ftp|file)://\S+)'

# Build a single giant topic pattern
topic_patterns = []
for t in topics:
    s, e = get_word_boundaries(t)
    topic_patterns.append(rf'(?:{s}{re.escape(t)}{e})')

# Group 2 is the topic match
combined_topic_pattern = r'(' + '|'.join(topic_patterns) + r')'

full_regex_str = ignore_pattern + r'|' + combined_topic_pattern
regex = re.compile(full_regex_str, flags=re.IGNORECASE)

topic_map_lower = {t.lower(): t for t in topics}

def replacer(match, current_file_stem):
    if match.group(1) is not None:
        return match.group(1)
    elif match.group(2) is not None:
        original_text = match.group(2)
        target_topic = topic_map_lower.get(original_text.lower())
        
        # Don't link if it's the current file
        if target_topic and target_topic != current_file_stem:
            if original_text == target_topic:
                return f"[[{target_topic}]]"
            else:
                return f"[[{target_topic}|{original_text}]]"
        return original_text
    return match.group(0)

for file in md_files:
    try:
        content = file.read_text(encoding='utf-8')
        
        # We need a closure to pass current_file_stem
        new_content = regex.sub(lambda m: replacer(m, file.stem), content)
        
        if new_content != content:
            file.write_text(new_content, encoding='utf-8')
            print(f"Updated {file.name}")
    except Exception as e:
        print(f"Error processing {file.name}: {e}")

print(f"Done linking in {time.time() - start_time:.2f} seconds.")
