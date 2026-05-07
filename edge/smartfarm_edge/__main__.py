from __future__ import annotations

import uvicorn

from smartfarm_edge.config import settings


def main() -> None:
    uvicorn.run(
        "smartfarm_edge.api:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=False,
        log_level="info",
    )


if __name__ == "__main__":
    main()

