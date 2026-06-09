#!/bin/bash
# Complete chaos testing workflow example

set -e  # Exit on error

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}Cockroach Cloud Chaos Testing Workflow${NC}"
echo -e "${YELLOW}========================================${NC}"
echo

# Check for API key
if [ -z "$CC_API_KEY" ]; then
    echo "Error: CC_API_KEY environment variable not set"
    echo "Please set it in .env file or export it: export CC_API_KEY=your-api-key"
    exit 1
fi

# Use CLUSTER_ID from environment or argument
CLUSTER_ID=${1:-$CLUSTER_ID}

if [ -z "$CLUSTER_ID" ]; then
    echo "Error: CLUSTER_ID not set"
    echo "Either set it in .env file or pass as argument: $0 <cluster-id>"
    exit 1
fi

echo -e "${GREEN}Step 1: List nodes in cluster${NC}"
echo "Command: disrupt nodes"
echo
disrupt nodes
echo

# Prompt for region and node
echo -e "${YELLOW}Enter the region code (e.g., us-central1):${NC}"
read -r REGION

echo -e "${YELLOW}Enter a node name to disrupt (from the list above):${NC}"
read -r NODE

echo
echo -e "${GREEN}Step 2: Generate disruption specification${NC}"
SPEC_FILE="disruption-test-$(date +%Y%m%d-%H%M%S).json"
echo "Command: disrupt generate-spec --region $REGION --node $NODE -o $SPEC_FILE"
echo
disrupt generate-spec --region "$REGION" --node "$NODE" -o "$SPEC_FILE"
echo

echo -e "${GREEN}Step 3: Review the specification${NC}"
echo "Generated specification:"
cat "$SPEC_FILE"
echo

echo -e "${YELLOW}Press Enter to continue with the disruption, or Ctrl+C to cancel...${NC}"
read -r

echo -e "${GREEN}Step 4: Execute the disruption${NC}"
echo "Command: disrupt disrupt --spec-file $SPEC_FILE"
echo
disrupt disrupt --spec-file "$SPEC_FILE"
echo

echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}Disruption is active!${NC}"
echo -e "${YELLOW}Run your chaos tests now...${NC}"
echo -e "${YELLOW}========================================${NC}"
echo
echo -e "${YELLOW}Press Enter when done testing to restore the cluster...${NC}"
read -r

echo -e "${GREEN}Step 5: Clear the disruption${NC}"
echo "Command: disrupt clear"
echo
disrupt clear
echo

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Workflow complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo
echo "Generated spec file saved as: $SPEC_FILE"
