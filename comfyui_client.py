
AI Influencer Automation Toolkit
Basic ComfyUI API Client

Connects to a local ComfyUI server,
checks its connection and submits workflows.
"""

import json
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from typing import Any, Dict


class ComfyUIClient:

    def __init__(
        self,
        server_url: str = "http://127.0.0.1:8188"
    ):
        self.server_url = server_url.rstrip("/")

    def check_connection(self) -> bool:
        """Check whether the ComfyUI server is running."""

        try:
            with urlopen(
                f"{self.server_url}/system_stats",
                timeout=5
            ) as response:
                return response.status == 200

        except (URLError, TimeoutError, OSError):
            return False

    def submit_workflow(
        self,
        workflow: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Submit an API-format workflow to ComfyUI.
        """

        if not isinstance(workflow, dict):
            raise ValueError(
                "Workflow must be a dictionary."
            )

        data = json.dumps({
            "prompt": workflow
        }).encode("utf-8")

        request = Request(
            url=f"{self.server_url}/prompt",
            data=data,
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:
            with urlopen(
                request,
                timeout=30
            ) as response:

                return json.loads(
                    response.read().decode("utf-8")
                )

        except HTTPError as error:
            raise RuntimeError(
                f"ComfyUI HTTP error: {error.code}"
            ) from error

        except (URLError, TimeoutError, OSError) as error:
            raise RuntimeError(
                f"Could not connect to ComfyUI: {error}"
            ) from error


   
if __name__ == "__main__":

    client = ComfyUIClient()

    print("Checking ComfyUI connection...")

    if client.check_connection():

        print("ComfyUI connected successfully!")

    else:

        print("ComfyUI server is not reachable.")
        print("Please check your server URL and connection.")