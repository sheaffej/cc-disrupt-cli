# Quick Start Guide

Get started with the Disrupt CLI in 5 minutes.

## 1. Install

```bash
# Clone the repository
git clone <repo-url>
cd disrupt

# Install with uv
uv sync
```

## 2. Set Up Authentication

### Get Your API Key

1. Go to CockroachDB Cloud → **Access Management** → **Service Accounts**
2. Click **Create** and follow the prompts
3. Copy the Secret key

### Configure Environment Variables

Create a `.env` file in the project directory:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
CC_API_KEY=your-api-key-here
CLUSTER_ID=your-cluster-id-here
```

**Alternative:** Export environment variables in your shell (useful for CI/CD):

```bash
export CC_API_KEY="your-api-key-here"
export CLUSTER_ID="your-cluster-id-here"
```

**Tip:** Add exports to your `~/.bashrc` or `~/.zshrc` to persist across sessions.

### Assign Permissions

1. In **Access Management** → **Service Accounts**, find your service account
2. Click the three-dots menu → **Edit Roles**
3. Add **Cluster Administrator** role for your target cluster

## 3. Get Your Cluster ID

1. Open your cluster in CockroachDB Cloud
2. Click **Actions** → **Get Support**
3. Copy the **Cluster Support ID**
4. Add it to your `.env` file as `CLUSTER_ID`

Example ID: `abc123-def456-ghi789`

## 4. List Your Nodes

```bash
# Uses CLUSTER_ID from .env
disrupt nodes

# Or specify cluster ID explicitly
disrupt nodes abc123-def456-ghi789
```

This shows all nodes in your cluster with their regions and status.

## 5. Run Your First Disruption

### Test a Single Node Failure

```bash
# Generate a spec file
disrupt generate-spec \
  --region us-central1 \
  --node cockroachdb-abc123 \
  -o my-test.json

# Review it
cat my-test.json

# Execute it (you'll be asked to confirm)
disrupt disrupt --spec-file my-test.json
```

### Or Use Inline Options

```bash
# Uses CLUSTER_ID from .env
disrupt disrupt --region us-central1 --node cockroachdb-abc123

# Or specify cluster ID explicitly
disrupt disrupt abc123-def456-ghi789 --region us-central1 --node cockroachdb-abc123
```

## 6. Restore Your Cluster

```bash
# Uses CLUSTER_ID from .env
disrupt clear

# Or specify cluster ID explicitly
disrupt clear abc123-def456-ghi789
```

## Common Scenarios

### Whole Region Failure

```bash
disrupt disrupt --region us-central1
```

### Multiple Node Failure

```bash
disrupt disrupt --region us-central1 \
  --node cockroachdb-abc123 \
  --node cockroachdb-def456
```

### Always Clear After Testing

```bash
disrupt clear
```

## Troubleshooting

### "API key required" Error

Make sure you've set the `CC_API_KEY` environment variable:

```bash
echo $CC_API_KEY  # Should show your key
```

If empty, either create a `.env` file or export it:

```bash
export CC_API_KEY="your-api-key"
```

### "CLUSTER_ID required" Error

Make sure you've set the `CLUSTER_ID` environment variable in your `.env` file or export it:

```bash
export CLUSTER_ID="abc123-def456-ghi789"
```

Or pass the cluster ID as an argument to each command.

### "401 Unauthorized" Error

Your service account needs the **Cluster Administrator** role for the target cluster:

1. Go to **Access Management** → **Service Accounts**
2. Edit your service account's roles
3. Add **Cluster Administrator** scoped to your cluster

### "Cluster not found" Error

Double-check your cluster ID. Get it from **Actions** → **Get Support** in the cluster page.

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check out the [examples/](examples/) directory for sample spec files
- Learn more about [Cockroach Cloud API](https://www.cockroachlabs.com/docs/api/cloud/)

## Tips

1. **Use spec files** for complex or repeatable tests
2. **Test in non-production first** to understand behavior
3. **Monitor your application** during disruptions
4. **Document your findings** for future reference
5. **Always restore** after testing with `disrupt clear`
