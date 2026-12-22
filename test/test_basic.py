import json

from pushikoo_sdk import Message
from pushikoo_sdk.markdown import to_text
from pushikoo_sdk.testing import plugin_client

from pushikoo_adapter_testpusher import TestPusher as Plugin


def message(body):
    return Message(
        source_id="one",
        ts="2026-12-21T12:34:00Z",
        title="Notice",
        author={"name": "Sam"},
        urls=["https://example.org/post"],
        body=body,
    )


async def test_delivery_and_template(capsys):
    async with plugin_client(Plugin()) as test:
        manifest = (await test.client.get("/manifest")).json()
        assert (
            manifest["name"] == "pushikoo-adapter-testpusher"
            and manifest["role"] == "pusher"
        )
        schema = manifest["config_schema"]
        field = schema["$defs"]["Authentication"]["properties"]["token"]
        assert field["writeOnly"] and "default" not in field
        ctx = {
            "config": {
                "authentications": {
                    "first": {},
                    "second": {"userid": "author", "token": "hidden"},
                }
            },
            "instance_config": {"auth": "second", "to_userid": "recipient"},
            "timezone": "Asia/Shanghai",
            "call_id": "run",
        }
        response = await test.call(
            "/pusher/push", message=message("**hello**"), context=ctx
        )
        assert response.json() == {"result": "ok"}
        output = capsys.readouterr().out
        assert "hidden" not in output
        row = json.loads(output)
        assert row["call_id"] == "run" and row["source_id"] == "one"
        assert row["sender"] == "author" and row["to_userid"] == "recipient"
        assert row["files"] == []
        assert (
            to_text(row["markdown"])
            == "Notice\n\nhello\n\nSam · 20:34\nhttps://example.org/post"
        )


async def test_image_and_attachment(capsys):
    async with plugin_client(Plugin()) as test:
        image = test.host.add_file(b"mock pixels", "image/png")
        file = test.host.add_file(b"sample")
        files = {
            image: test.host.info(image)
            | {"width": 2, "height": 2, "public_url": "https://example.org/private"},
            file: test.host.info(file),
        }
        picture = f"![image](pushikoo://files/{image})"
        body = f"{picture}{picture} [file](pushikoo://files/{file})"
        response = await test.call(
            "/pusher/push", message=message(body), context={"files": files}
        )
        assert response.status_code == 200
        out = capsys.readouterr().out
        assert (
            "private" not in out
            and "http://host" not in out
            and "mock pixels" not in out
        )
        row = json.loads(out)
        assert body in row["markdown"] and row["to_userid"] == "123456"
        assert row["files"] == [
            {
                "id": key,
                "mime": info["mime"],
                "size": info["size"],
                "sha256": info["sha256"],
            }
            for key, info in files.items()
        ]


async def test_download_failure_no_delivery(capsys):
    async with plugin_client(Plugin()) as test:
        key = test.host.add_file(b"data")
        info = test.host.info(key)
        del test.host.files[key]
        response = await test.call(
            "/pusher/push",
            message=message(f"[file](pushikoo://files/{key})"),
            context={"files": {key: info}},
        )
        assert response.json()["code"] == "file_transfer"
        assert not capsys.readouterr().out


async def test_unknown_account(capsys):
    async with plugin_client(Plugin()) as test:
        response = await test.call(
            "/pusher/push",
            message=message("hello"),
            context={"instance_config": {"auth": "missing"}},
        )
        assert (
            response.json()["code"] == "unknown_account"
            and not response.json()["retryable"]
        )
        assert not capsys.readouterr().out
