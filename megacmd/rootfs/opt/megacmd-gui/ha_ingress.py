import os
from runpy import run_module

from nicegui import app
from starlette.datastructures import MutableHeaders
from starlette.types import ASGIApp, Receive, Scope, Send


class HomeAssistantIngressMiddleware:
    def __init__(self, app: ASGIApp, ingress_path: str) -> None:
        self.app = app
        self.ingress_path = ingress_path

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http":
            headers = MutableHeaders(scope=scope)
            # NiceGUI reads X-Forwarded-Prefix. Older HA versions send X-Ingress-Path.
            if self.ingress_path and self.ingress_path in (
                headers.get("x-forwarded-prefix"),
                headers.get("x-ingress-path"),
            ):
                headers["x-forwarded-prefix"] = self.ingress_path
            elif "x-forwarded-prefix" in headers:
                del headers["x-forwarded-prefix"]

        await self.app(scope, receive, send)


if __name__ == "__main__":
    app.add_middleware(
        HomeAssistantIngressMiddleware, ingress_path=os.environ.get("PATH_PREFIX", "")
    )
    run_module("main", run_name="__main__", alter_sys=True)
