import os
import re
from pathlib import Path

vault_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"
md_files = list(Path(vault_dir).rglob("*.md"))

topics = [file.stem for file in md_files]
topics = [t for t in topics if t]
topics.sort(key=len, reverse=True)

if not topics:
    print("No topics found.")
    exit(0)

print(f"Found {len(topics)} topics: {topics}")

def get_word_boundaries(topic):
    # \w includes [a-zA-Z0-9_]
    # If topic starts with \w, use \b. Else use something else (e.g. positive lookahead or just nothing)
    start = r'\b' if re.match(r'^\w', topic) else r'(?<!\S)'
    end = r'\b' if re.search(r'\w$', topic) else r'(?!\S)'
    return start, end

def replace_topic(text, topic):
    escaped_topic = re.escape(topic)
    start_bound, end_bound = get_word_boundaries(topic)
    
    ignore_pattern = r'(?:\A---\r?\n[\s\S]*?\n---)|(```[\s\S]*?```|`[^`\n]*`|\[\[[^\]]*\]\]|!?\[[^\]]*\]\([^\)]*\)|\b(?:https?|ftp|file)://\S+)'
    topic_pattern = rf'({start_bound}{escaped_topic}{end_bound})'

    regex = re.compile(ignore_pattern + r'|' + topic_pattern, flags=re.IGNORECASE)
    
    def replacer(match):
        if match.group(1) is not None:
            return match.group(1)
        elif match.group(2) is not None:
            original_text = match.group(2)
            if original_text == topic:
                return f"[[{topic}]]"
            else:
                return f"[[{topic}|{original_text}]]"
        return match.group(0)

    return regex.sub(replacer, text)

for file in md_files:
    try:
        content = file.read_text(encoding='utf-8')
        new_content = content
        for topic in topics:
            # Avoid linking a file to itself (optional but usually good practice)
            if topic != file.stem:
                new_content = replace_topic(new_content, topic)
        
        if new_content != content:
            file.write_text(new_content, encoding='utf-8')
            print(f"Updated {file.name}")
    except Exception as e:
        print(f"Error processing {file.name}: {e}")

print("Done linking.")
