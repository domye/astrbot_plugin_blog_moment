"""
博客说说插件
"""

from astrbot.api import logger
from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register

from .core.client import MomentClient


@register(
    "astrbot_plugin_blog_moment",
    "domye",
    "博客说说",
    "1.0.0",
    "https://github.com/domye/astrbot_plugin_blog_moment"
)
class BlogMomentPlugin(Star):
    def __init__(self, context: Context, config: dict = None):
        super().__init__(context)
        self.config = config or {}
        
        moment_secret = self.config.get("moment_secret", "")
        api_url = self.config.get("api_url", "")
        
        if not moment_secret or not api_url:
            logger.warning("[BlogMoment] moment_secret 或 api_url 未配置，插件将无法正常工作")
        
        self.client = MomentClient(api_url, moment_secret)
        logger.info("[BlogMoment] 插件初始化完成")

    async def terminate(self):
        logger.info("[BlogMoment] 插件已终止")

    @filter.command("说说")
    async def cmd_moment(self, event: AstrMessageEvent, content: str = ""):
        if not content:
            yield event.plain_result("请输入说说内容，例如：说说 今天天气真好")
            return
        
        try:
            result = await self.client.post_moment(content)
            yield event.plain_result(f"说说发送成功！")
        except Exception as e:
            logger.error(f"[BlogMoment] 发送失败: {e}")
            yield event.plain_result(f"发送失败: {e}")
