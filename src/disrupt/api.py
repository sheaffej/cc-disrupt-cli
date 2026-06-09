"""Cockroach Cloud Disruption API client."""

import os
from typing import Any

import httpx


class DisruptionAPIError(Exception):
    """Exception raised for Disruption API errors."""


class DisruptionClient:
    """Client for the Cockroach Cloud Disruption API."""

    BASE_URL = "https://cockroachlabs.cloud/api/v1"

    def __init__(self, api_key: str | None = None):
        """Initialize the client with an API key.

        Args:
            api_key: Cockroach Cloud API key. If None, will try to read from
                     CC_API_KEY environment variable.
        """
        self.api_key = api_key or os.getenv("CC_API_KEY")
        if not self.api_key:
            raise DisruptionAPIError(
                "API key required. Set CC_API_KEY environment variable or pass api_key parameter."
            )

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def list_nodes(self, cluster_id: str) -> dict[str, Any]:
        """List all nodes in a cluster.

        Args:
            cluster_id: The cluster ID

        Returns:
            Dictionary containing node information

        Raises:
            DisruptionAPIError: If the API request fails
        """
        url = f"{self.BASE_URL}/clusters/{cluster_id}/nodes"

        try:
            with httpx.Client() as client:
                response = client.get(url, headers=self.headers, timeout=30.0)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPStatusError as e:
            raise DisruptionAPIError(
                f"Failed to list nodes: {e.response.status_code} - {e.response.text}"
            ) from e
        except httpx.RequestError as e:
            raise DisruptionAPIError(f"Request failed: {e}") from e

    def create_disruption(
        self, cluster_id: str, disruption_spec: dict[str, Any]
    ) -> dict[str, Any]:
        """Create a disruption (simulate failure).

        Args:
            cluster_id: The cluster ID
            disruption_spec: Disruption specification with regional_disruptor_specifications

        Returns:
            API response

        Raises:
            DisruptionAPIError: If the API request fails
        """
        url = f"{self.BASE_URL}/clusters/{cluster_id}/disrupt"

        try:
            with httpx.Client() as client:
                response = client.put(
                    url, headers=self.headers, json=disruption_spec, timeout=30.0
                )
                response.raise_for_status()
                return response.json() if response.content else {}
        except httpx.HTTPStatusError as e:
            raise DisruptionAPIError(
                f"Failed to create disruption: {e.response.status_code} - {e.response.text}"
            ) from e
        except httpx.RequestError as e:
            raise DisruptionAPIError(f"Request failed: {e}") from e

    def clear_disruption(self, cluster_id: str) -> dict[str, Any]:
        """Clear all disruptions (restore cluster).

        Args:
            cluster_id: The cluster ID

        Returns:
            API response

        Raises:
            DisruptionAPIError: If the API request fails
        """
        url = f"{self.BASE_URL}/clusters/{cluster_id}/disrupt"

        try:
            with httpx.Client() as client:
                response = client.put(url, headers=self.headers, timeout=30.0)
                response.raise_for_status()
                return response.json() if response.content else {}
        except httpx.HTTPStatusError as e:
            raise DisruptionAPIError(
                f"Failed to clear disruption: {e.response.status_code} - {e.response.text}"
            ) from e
        except httpx.RequestError as e:
            raise DisruptionAPIError(f"Request failed: {e}") from e
