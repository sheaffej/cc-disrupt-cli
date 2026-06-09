# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-06-09

### Added
- Initial release of the Disrupt CLI
- `nodes` command to list cluster nodes
- `disrupt` command to create disruptions (whole region, single node, or multiple nodes)
- `clear` command to restore cluster after disruption
- `generate-spec` command to create disruption specification JSON files
- Support for reading API key from `CRDB_API_KEY` environment variable
- Rich console output with tables and colored formatting
- Confirmation prompts for destructive operations
- Example disruption specification files
- Comprehensive documentation (README, QUICKSTART)
- Python API client for programmatic usage

### Features
- Whole region failure simulation
- Single node failure simulation
- Multiple node failure simulation
- Interactive confirmation before executing disruptions
- JSON spec file support for complex or repeatable tests
- Pretty-printed JSON output
- Colored and formatted console output using Rich

[0.1.0]: https://github.com/yourusername/disrupt/releases/tag/v0.1.0
