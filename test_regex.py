import re
text = """---
title: test
---
Here is Inducement (IDM)
"""
topic = 'Inducement (IDM)'
escaped_topic = re.escape(topic)
start_bound = r'\b'
end_bound = r'(?!\w)'

ignore_pattern = r'(?:\A---\r?\n[\s\S]*?\n---)|(```[\s\S]*?```|`[^`\n]*`|\[\[[^\]]*\]\]|!?\[[^\]]*\]\([^\)]*\)|\b(?:https?|ftp|file)://\S+)'
topic_pattern = rf'({start_bound}{escaped_topic}{end_bound})'

regex = re.compile(ignore_pattern + r'|' + topic_pattern, flags=re.IGNORECASE)
for m in regex.finditer(text):
    print(m.groups())
