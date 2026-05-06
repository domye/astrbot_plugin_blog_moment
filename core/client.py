import aiohttp

from astrbot.api import logger


class MomentClient:
    def __init__(self, api_url: str, moment_secret: str):
        self.api_url = api_url.rstrip("/")
        self.moment_secret = moment_secret

    async def post_moment(self, content: str) -> dict:
        url = f"{self.api_url}/api/v1/moments"
        headers = {"X-Moment-Secret": self.moment_secret, "Content-Type": "application/json"}
        payload = {"content": content}

        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload, headers=headers) as resp:
                body = await resp.json()
                if resp.status != 200 and resp.status != 201:
                    logger.error(f"[BlogMoment] 发送说说失败: {resp.status} {body}")
                    raise Exception(f"API错误 {resp.status}: {body}")
                logger.info(f"[BlogMoment] 说说发送成功: {body}")
                return body
