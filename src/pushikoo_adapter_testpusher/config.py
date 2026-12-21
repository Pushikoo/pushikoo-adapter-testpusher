from pydantic import BaseModel, Field


class Authentication(BaseModel):
    token: str = Field(
        "",
        repr=False,
        json_schema_extra={"writeOnly": True},
        description="模拟发送凭据",
    )
    userid: str = "123456"


class AdapterConfig(BaseModel):
    authentications: dict[str, Authentication] = Field(
        default_factory=lambda: {"my1": Authentication(), "my2": Authentication()},
        description="可选的模拟发送账号，按别名引用",
    )


class InstanceConfig(BaseModel):
    auth: str = Field("my1", description="发送账号别名")
    to_userid: str = Field("123456", description="模拟接收用户 ID")
