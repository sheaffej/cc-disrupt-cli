#!/usr/bin/env python3
"""Example of using the Disruption API client programmatically."""

import os
from dotenv import load_dotenv
from disrupt import DisruptionClient, DisruptionAPIError

# Load environment variables from .env file
load_dotenv()


def main():
    # Initialize the client with your API key
    # The client will automatically read from CC_API_KEY env var
    client = DisruptionClient()

    # Or pass the API key explicitly
    # client = DisruptionClient(api_key="your-api-key")

    # Get cluster ID from environment variable
    cluster_id = os.getenv("CLUSTER_ID", "your-cluster-id")

    try:
        # List all nodes in the cluster
        print("Listing nodes...")
        nodes_result = client.list_nodes(cluster_id)

        for node in nodes_result.get("nodes", []):
            print(
                f"  - {node['name']} in {node['region_name']} ({node['status']})"
            )

        # Create a disruption - single node failure
        print("\nCreating single node disruption...")
        disruption_spec = {
            "regional_disruptor_specifications": [
                {
                    "region_code": "us-central1",
                    "is_whole_region": False,
                    "pods": ["cockroachdb-abc123"],
                }
            ]
        }

        result = client.create_disruption(cluster_id, disruption_spec)
        print("Disruption created successfully!")
        print(result)

        # Run your chaos tests here...
        input("\nPress Enter when you're done testing...")

        # Clear the disruption
        print("\nClearing disruption...")
        result = client.clear_disruption(cluster_id)
        print("Disruption cleared successfully!")
        print(result)

    except DisruptionAPIError as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
