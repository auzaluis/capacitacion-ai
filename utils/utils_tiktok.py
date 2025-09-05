import os
from TikTokApi import TikTokApi
from dotenv import load_dotenv
load_dotenv()

tiktok_account = os.getenv('tiktok_account')

async def get_comments(video_ids):
    all_comments = {}
    async with TikTokApi() as api:
        await api.create_sessions(
            starting_url=f'https://www.tiktok.com/{tiktok_account}',
            num_sessions=1,
            sleep_after=3,
            headless=False
        )
        for vid in video_ids:
            video = api.video(id=vid)
            comments = []
            async for comment in video.comments(count=30):
                comments.append(comment.as_dict)
            all_comments[vid] = comments
    return all_comments