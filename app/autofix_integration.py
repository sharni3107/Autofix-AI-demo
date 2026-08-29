import os
import traceback

import httpx
from dotenv import load_dotenv
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

load_dotenv()


class AutoFixLoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        try:
            response = await call_next(request)
            return response

        except Exception as exc:

            stack_trace = traceback.format_exc()

            payload = {
                "level": "error",
                "message": str(exc),
                "stack_trace": stack_trace,
                "endpoint": f"{request.method} {request.url.path}",
                "metadata": {
                    "http_status": 500
                }
            }

            url = os.getenv("AUTOFIX_INGESTION_URL")
            api_key = os.getenv("AUTOFIX_API_KEY")

            if url and api_key:
                try:
                    async with httpx.AsyncClient(timeout=5.0) as client:
                        response = await client.post(
                            url,
                            json=payload,
                            headers={
                                "X-API-Key": api_key,
                                "Content-Type": "application/json",
                            },
                        )

                        print(
                            "[AutoFix] log:",
                            response.status_code,
                            response.text,
                        )

                except Exception as send_error:
                    print(
                        "[AutoFix] failed to send log:",
                        send_error,
                    )

            raise