from importlib.metadata import version
from zoneinfo import ZoneInfo

from pushikoo_sdk import Message, PluginError, Pusher, create_app
from pushikoo_sdk.context import CallContext
from pushikoo_sdk.markdown import escape

from .api import FileReceipt, deliver
from .config import AdapterConfig, InstanceConfig


def compose(message: Message, timezone: str) -> str:
    """Title, body and footer as one Markdown document."""
    author = message.author.name if message.author else None
    time = message.ts.astimezone(ZoneInfo(timezone)).strftime("%H:%M")
    meta = " · ".join(value for value in (author, time, *message.details) if value)
    footer = "\\\n".join([escape(meta), *(f"<{url}>" for url in message.urls if url)])
    blocks = [escape(message.title or ""), message.body.strip(), footer]
    return "\n\n".join(block for block in blocks if block)


class TestPusher(Pusher):
    name = "pushikoo-adapter-testpusher"
    version = version(name)
    config_model = AdapterConfig
    instance_config_model = InstanceConfig

    async def push(
        self, ctx: CallContext[AdapterConfig, InstanceConfig], message: Message
    ) -> None:
        account = ctx.config.authentications.get(ctx.instance_config.auth)
        if account is None:
            raise PluginError("unknown_account", "auth 未匹配任何模拟发送账号")

        # The host supplies one entry per distinct file, even for repeated images.
        files = []
        for key, info in ctx.files.items():
            data = await ctx.download(f"pushikoo://files/{key}")
            files.append(FileReceipt(key, info.mime, len(data), info.sha256))
        deliver(
            sender=account.userid,
            to_userid=ctx.instance_config.to_userid,
            call_id=ctx.call_id,
            source_id=message.source_id,
            markdown=compose(message, ctx.timezone),
            files=files,
        )


app = create_app(TestPusher())
