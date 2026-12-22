# pushikoo-adapter-testpusher

Example [Pushikoo](https://github.com/Pushikoo/Pushikoo) pusher and template for new pushers. It writes each message as one JSON line to stdout and sends nothing.

## Configuration

| Scope | Field | Default | Meaning |
|---|---|---|---|
| Plugin | `authentications.<name>.userid` | `"123456"` | Sender written to the output |
| Plugin | `authentications.<name>.token` | `""` | Example of a secret field, not checked |
| Instance | `auth` | `"my1"` | Name of an entry in `authentications`. `my1` and `my2` exist by default |
| Instance | `to_userid` | `"123456"` | Recipient written to the output |

An unknown `auth` returns the non-retryable error `unknown_account`.

## Output

The line has `"event": "testpush"`, `call_id`, `source_id`, `sender`, `to_userid`, `markdown` and `files` with ID, type, size and SHA-256 of each file. All files are downloaded and verified first; if a download fails, nothing is written. The log contains the message text, so use test data only.

## Deployment

Add the service to the Compose project of the [Pushikoo](https://github.com/Pushikoo/Pushikoo) host:

```yaml
services:
  testpusher:
    image: ghcr.io/pushikoo/pushikoo-adapter-testpusher:<version>
    restart: unless-stopped
    environment:
      PUSHIKOO_URL: http://pushikoo:8000
      PUSHIKOO_PLUGIN_URL: http://testpusher:8000
      PUSHIKOO_JOIN_SECRET: ${PUSHIKOO_JOIN_SECRET}
```

`PUSHIKOO_JOIN_SECRET` is the registration secret of the host. The plugin registers itself; do not publish its port. The plugin keeps no state and needs no volume.

## Development

```sh
uv sync --locked
uv run ruff check && uv run ruff format --check
uv run pytest -q
docker build -t pushikoo-adapter-testpusher:local .
```

The tests run offline. CI also runs the [conformance checker](https://github.com/Pushikoo/Pushikoo/blob/main/protocol/README.md#conformance-checker) against the image. A `vX.Y.Z` tag publishes the image and creates a GitHub release.
