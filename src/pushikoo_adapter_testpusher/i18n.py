"""Configuration form translations."""

DATA = {
    "plugin.authentications": {
        "zh": {
            "title": "模拟发送账号",
            "description": "给每个模拟发送账号起一个别名，实例里填别名来选用；默认包含 "
            "`my1`、`my2`，仅用于测试。",
        },
        "en": {
            "title": "Mock sender accounts",
            "description": "Give each mock sender account an alias and "
            "enter it in the instance to use it; includes "
            "`my1` and `my2`. Test use only.",
        },
        "ja": {
            "title": "テスト用送信アカウント",
            "description": "テスト用送信アカウントごとに別名を付け、インスタンスにその別名を入力して使います。既定では "
            "`my1`、`my2` があります。テスト専用です。",
        },
    },
    "plugin.$defs.Authentication": {
        "zh": {
            "title": "模拟账号",
            "description": "一条模拟发送账号配置；仅用于测试。",
        },
        "en": {
            "title": "Mock account",
            "description": "One mock sender account configuration. Test use only.",
        },
        "ja": {
            "title": "テスト用アカウント",
            "description": "1 件のテスト用送信アカウント設定です。テスト専用です。",
        },
    },
    "plugin.authentications.*.token": {
        "zh": {
            "title": "模拟令牌",
            "description": "测试用凭据，不会用于真实认证；请勿填写真实密钥。",
        },
        "en": {
            "title": "Mock token",
            "description": "Credential for tests only; not used for "
            "real authentication. Do not enter a "
            "real secret.",
        },
        "ja": {
            "title": "テスト用トークン",
            "description": "テスト専用の認証情報で、実際の認証には使われません。本物のシークレットは入力しないでください。",
        },
    },
    "plugin.authentications.*.userid": {
        "zh": {
            "title": "发送者 ID",
            "description": "模拟发送账号的用户 ID，默认 `123456`；仅用于测试。",
        },
        "en": {
            "title": "Sender ID",
            "description": "User ID for the mock sender account; "
            "defaults to `123456`. Test use only.",
        },
        "ja": {
            "title": "送信者 ID",
            "description": "テスト用送信アカウントのユーザー ID で、既定は `123456` "
            "です。テスト専用です。",
        },
    },
    "instance.auth": {
        "zh": {
            "title": "发送账号别名",
            "description": "填写插件级模拟发送账号的别名，默认 `my1`；别名不存在时会推送失败，仅用于测试。",
        },
        "en": {
            "title": "Sender account alias",
            "description": "Enter the alias from the plugin-level mock sender "
            "accounts; defaults to `my1`. Pushes fail if the alias "
            "does not exist. Test use only.",
        },
        "ja": {
            "title": "送信アカウント別名",
            "description": "プラグイン設定のテスト用送信アカウントにある別名を入力します。既定は `my1` "
            "です。別名がない場合は送信に失敗します。テスト専用です。",
        },
    },
    "instance.to_userid": {
        "zh": {
            "title": "接收用户 ID",
            "description": "模拟接收消息的用户 ID，默认 `123456`；仅用于测试。",
        },
        "en": {
            "title": "Recipient user ID",
            "description": "Mock recipient user ID; defaults to `123456`. Test "
            "use only.",
        },
        "ja": {
            "title": "受信ユーザー ID",
            "description": "テスト用の受信ユーザー ID で、既定は `123456` です。テスト専用です。",
        },
    },
}


def extra(path: str) -> dict:
    return {"x-i18n": DATA[path]}
