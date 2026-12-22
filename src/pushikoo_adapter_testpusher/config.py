from pydantic import BaseModel, ConfigDict, Field

from .i18n import extra


class Authentication(BaseModel):
    model_config = ConfigDict(json_schema_extra=extra("plugin.$defs.Authentication"))
    token: str = Field(
        "",
        repr=False,
        json_schema_extra={
            **extra("plugin.authentications.*.token"),
            "writeOnly": True,
        },
        description="模拟发送凭据",
    )
    userid: str = Field(
        "123456", json_schema_extra=extra("plugin.authentications.*.userid")
    )


class AdapterConfig(BaseModel):
    authentications: dict[str, Authentication] = Field(
        default_factory=lambda: {"my1": Authentication(), "my2": Authentication()},
        description="可选的模拟发送账号，按别名引用",
        json_schema_extra=extra("plugin.authentications"),
    )


class InstanceConfig(BaseModel):
    auth: str = Field(
        "my1",
        description="发送账号别名",
        json_schema_extra=extra("instance.auth"),
    )
    to_userid: str = Field(
        "123456",
        description="模拟接收用户 ID",
        json_schema_extra=extra("instance.to_userid"),
    )
