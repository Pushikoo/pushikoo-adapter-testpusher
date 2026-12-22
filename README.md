# pushikoo-adapter-testpusher

Python 3.12 · [Pushikoo SDK](https://github.com/Pushikoo/pushikoo-sdk-python/tree/v0.3.0) · HTTP 协议 1.0.0 · AGPL-3.0-only

异步 Pusher 模板。通过 SDK 默认头尾模板拼出标题、作者、带时区时间、正文和原文链接；在全部文件下载成功后向 stdout 输出一行 JSON，**不会向真实用户发送消息**。

## 配置与行为

- 插件级 `authentications` 是按别名索引的对象。默认包含 `my1`、`my2`，每项有 `userid`（默认 `"123456"`）和 `token`（默认空，writeOnly 字符串）。例如 `{"authentications":{"my1":{"userid":"sender"},"my2":{"userid":"other"}}}`。模拟接收端不验证凭据，不要填真实密钥。
- 实例级 `{"auth":"my1","to_userid":"123456"}`。`auth` 必须引用已配置的账号，否则返回不可重试的 `unknown_account`。
- 按 `ctx.files` 枚举图片和附件，使用 `await ctx.download(uri)` 通过带会话鉴权的 internal_url 下载并校验。相同图片多次引用只下载一次。下载失败不输出成功记录。
- `docker logs` 中筛选 `"event": "testpush"`，核对 `call_id`、`source_id`、`sender`、`to_userid`、`markdown` 和 `files`（每项有 id、mime、size 和 sha256）。输出保留逻辑 URI，不打印账号 token、下载链接或文件内容。**日志包含目标和消息正文，仅限测试数据。**

与 testgetter 和 testprocesser 联调：基线后将 getter 的 `count` 从 2 改到 4，应看到一条 `source_id=post-3` 的投递，文件包含 `image/png` 和 `text/plain`。一致性测试中的 `allow-push: true` 只适用于这个 stdout 示例，真实插件要改用隔离目标。

## 启动

与主程序共用 compose 内网，在已有的 `services` 下添加以下服务。示例无持久状态，不需要数据卷，不向宿主机暴露端口。注册密钥使用主程序的同一环境变量，不要提交到仓库。

```yaml
services:
  testpusher:
    image: ghcr.io/pushikoo/pushikoo-adapter-testpusher:rewrite
    restart: unless-stopped
    environment:
      PUSHIKOO_URL: http://pushikoo:8000
      PUSHIKOO_PLUGIN_URL: http://testpusher:8000
      PUSHIKOO_JOIN_SECRET: ${PUSHIKOO_JOIN_SECRET}
```

SDK 在注册后提供受保护的 `/manifest`、`/health` 和 `POST /pusher/push`。每个容器只运行一个 worker。

## 开发与发布

```bash
uv sync --locked
uv run ruff check
uv run ruff format --check
uv run pytest -q
docker build --pull -t testpusher:local .
```

[测试](test/test_basic.py) 用 SDK 的假宿主调用插件，不依赖线上环境。推送 `rewrite` 后 [GitHub Actions](.github/workflows/image.yml) 先跑测试，再构建镜像、运行独立协议 1.0.0 一致性检查。通过后发布 `:rewrite` 和 `:sha-<7 位提交哈希>`；固定版本测试建议用后者。正式版标签 `vX.Y.Z` 对应镜像 `:X.Y.Z`。不再发布到 PyPI。
