#!/usr/bin/env python3

import difflib
import os
import sys

FOLDER_PATH = '/home/absobel/Mir/Other/DA/Obsidian/'
PUBLISH_FLAG = 'dg-publish: true'

for root, dirs, files in os.walk(FOLDER_PATH):
    for file in files:
        if "TODO" in file or "README" in file:
            continue
        if file.endswith('.md'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            if PUBLISH_FLAG in content:
                continue
            print(f'Adding flag to: {file_path}')
            if content.startswith('---'):
                new_content = content.replace('---', f'---\n{PUBLISH_FLAG}', 1)
            else:
                new_content = f'---\n{PUBLISH_FLAG}\n---\n{content}'
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
            print(''.join(difflib.unified_diff(
                content.splitlines(keepends=True),
                new_content.splitlines(keepends=True),
                fromfile=file_path, tofile=file_path+' (new)', lineterm=''
            )))
