# Disrupt CLI

A command-line tool for the Cockroach Cloud Disruption API, enabling chaos testing on CockroachDB Cloud Advanced clusters.

## Features

- **List cluster nodes**: View all nodes in a cluster with their regions and status
- **Simulate failures**: Create disruptions for chaos testing
  - Whole region failures
  - Single node failures
  - Multiple node failures
- **Clear disruptions**: Restore cluster to normal state
- **Generate specs**: Create disruption specification JSON files

## Installation

### Using uv (recommended)

```bash
# Clone the repository
git clone <repo-url>
cd disrupt

# Install dependencies
uv sync

# Run the CLI
uv run disrupt --help
```

### Using pip

```bash
# Install from source
pip install -e .

# Run the CLI
disrupt --help
```

## Prerequisites

### 1. Create a Service Account

1. In CockroachDB Cloud, go to **Access Management** → **Service Accounts**
2. Click **Create**
3. Enter an **Account name** and **Description**
4. Enter the **API key name** and click **Create**
5. **Copy the Secret key** and store it securely
6. Confirm creation

### 2. Assign Cluster Administrator Role

1. Go to **Access Management** → **Service Accounts**
2. Click the three-dots **Action** button for your service account → **Edit Roles**
3. Add a **Cluster Administrator** role scoped to your target Advanced cluster

### 3. Configure Environment Variables

Create a `.env` file in your project directory:

```bash
cp .env.example .env
```

Edit `.env` and set your credentials:

```bash
CC_API_KEY=your-api-key-here
CLUSTER_ID=your-cluster-id-here
```

Alternatively, export environment variables:

```bash
export CC_API_KEY=<your-api-key>
export CLUSTER_ID=<your-cluster-id>
```

Or pass them via command-line flags (see Usage section).

### 4. Get Your Cluster ID

1. In your cluster page, click **Actions** → **Get Support**
2. Copy the **Cluster Support ID**

## Usage

### List Nodes

View all nodes in a cluster:

```bash
# Using CLUSTER_ID from .env
disrupt nodes

# Or specify cluster ID explicitly
disrupt nodes <cluster-id>
```

Example output:
```
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━┓
┃ Name               ┃ Region      ┃ Status ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━┩
│ cockroachdb-sll26  │ ap-south-1  │ LIVE   │
│ cockroachdb-9s454  │ ap-south-1  │ LIVE   │
│ cockroachdb-dj9wg  │ ap-south-1  │ LIVE   │
└────────────────────┴─────────────┴────────┘
```

### Create Disruptions

#### Whole Region Failure

Simulate failure of an entire region:

```bash
# Using CLUSTER_ID from .env
disrupt disrupt --region us-central1

# Or specify cluster ID explicitly
disrupt disrupt <cluster-id> --region us-central1
```

#### Single Node Failure

Simulate failure of one node:

```bash
disrupt disrupt --region ap-south-1 --node cockroachdb-sll26
```

#### Multiple Node Failure

Simulate failure of multiple nodes in the same region:

```bash
disrupt disrupt --region ap-south-1 \
  --node cockroachdb-sll26 \
  --node cockroachdb-9s454
```

#### Using a Spec File

Create a disruption from a JSON specification file:

```bash
disrupt disrupt --spec-file disruption.json
```

### Clear Disruptions

Restore the cluster to normal state:

```bash
# Using CLUSTER_ID from .env
disrupt clear

# Or specify cluster ID explicitly
disrupt clear <cluster-id>
```

### Generate Specification Files

Generate a JSON specification without executing it:

```bash
# Whole region
disrupt generate-spec --region us-central1 -o disruption.json

# Single node
disrupt generate-spec --region ap-south-1 --node cockroachdb-sll26 -o disruption.json

# Multiple nodes
disrupt generate-spec \
  --region ap-south-1 \
  --node cockroachdb-sll26 \
  --node cockroachdb-9s454 \
  -o disruption.json
```

## Disruption Specification Format

The disruption specification is a JSON object with the following structure:

### Whole Region Failure

```json
{
  "regional_disruptor_specifications": [
    {
      "region_code": "ap-south-1",
      "is_whole_region": true
    }
  ]
}
```

### Node Failure(s)

```json
{
  "regional_disruptor_specifications": [
    {
      "region_code": "ap-south-1",
      "is_whole_region": false,
      "pods": ["cockroachdb-sll26", "cockroachdb-9s454"]
    }
  ]
}
```

## Examples

### Complete Chaos Test Workflow

```bash
# 1. Configure .env file
cp .env.example .env
# Edit .env and set CC_API_KEY and CLUSTER_ID

# 2. List nodes to identify targets
disrupt nodes

# 3. Create a disruption specification
disrupt generate-spec \
  --region us-central1 \
  --node cockroachdb-abc123 \
  -o test-disruption.json

# 4. Review the specification
cat test-disruption.json

# 5. Execute the disruption
disrupt disrupt --spec-file test-disruption.json

# 6. Run your chaos tests...

# 7. Clear the disruption when done
disrupt clear
```

### Quick Single Node Test

```bash
# Configure .env first (or export CC_API_KEY and CLUSTER_ID)

# Disrupt a single node
disrupt disrupt --region us-central1 --node cockroachdb-abc123

# Restore after testing
disrupt clear
```

## Development

### Running Tests

```bash
# Install dev dependencies
uv sync --dev

# Run tests (when available)
uv run pytest
```

### Code Style

The project uses modern Python type hints and follows PEP 8 guidelines.

## API Reference

The CLI uses the following Cockroach Cloud API endpoints:

- `GET /api/v1/clusters/<cluster-id>/nodes` - List cluster nodes
- `PUT /api/v1/clusters/<cluster-id>/disrupt` - Create/clear disruptions

## License

MIT

## Support

For issues related to:
- **This CLI tool**: Open an issue in this repository
- **Cockroach Cloud API**: Contact Cockroach Labs support
- **CockroachDB Cloud**: Visit [CockroachDB Cloud Documentation](https://www.cockroachlabs.com/docs/cockroachcloud/)
