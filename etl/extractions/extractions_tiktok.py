from utils.utils_tiktok import *
import asyncio
import json
import os

video_ids = [
    7530433878712995128,
    7532627345232973062,
    7540763314603691269,
    7532618680170056966,
    7518071754263219512    
]
comments_dict = asyncio.run(get_comments(video_ids))

output_path = os.path.join(os.path.dirname(__file__), '../../data/raw/tiktok_comments.json')
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(comments_dict, f, ensure_ascii=False, indent=2)