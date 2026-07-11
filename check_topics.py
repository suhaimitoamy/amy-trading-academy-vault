import os

vault_dir = "/storage/emulated/0/Download/obsidian/Amy_Trading_Academy_Vault"
topics = {
    "Risk Reward": ["risk", "reward", "rr "],
    "Drawdown": ["drawdown"],
    "Over Leverage": ["leverage", "overleverage", "margin"],
    "Stop Loss": ["stop loss", "sl", "stop hunt"],
    "Invalidasi": ["invalid", "invalidasi"],
    "RBS / SBR": ["rbs", "sbr", "support become", "resistance become"],
    "Reversal": ["reversal"],
    "Timeframe": ["timeframe", "htf", "ltf"],
    "Scalper": ["scalp", "scalper", "scalping"]
}

found_topics = {k: [] for k in topics.keys()}

for root, dirs, files in os.walk(vault_dir):
    if '.obsidian' in root or '.git' in root or '.trash' in root:
        continue
    for file in files:
        if file.endswith('.md'):
            file_lower = file.lower()
            for topic, keywords in topics.items():
                if any(kw in file_lower for kw in keywords):
                    # To avoid matching things like "slow" for "sl", we should be careful.
                    if "sl" in keywords and "sl" in file_lower:
                        # only if it's 'sl' as a word boundary
                        import re
                        if not re.search(r'\bsl\b', file_lower) and "stop loss" not in file_lower and "stop hunt" not in file_lower:
                            continue
                    found_topics[topic].append(file.replace('.md', ''))

for topic, files in found_topics.items():
    print(f"=== {topic} ===")
    if files:
        for f in files[:5]: # print first 5 to avoid clutter
            print(f" - {f}")
        if len(files) > 5:
            print(f"   ... dan {len(files)-5} materi lainnya.")
    else:
        print(" [TIDAK ADA MATERI MANDIRI]")
    print("")

