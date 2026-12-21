# mcp-uuid

## Release

Register `conao3/python-mcp-uuid` and `release.yml` as a trusted publisher on PyPI with the `pypi` environment.
From the repository root, run:

```sh
gh workflow run release.yml --ref master -f version_bump=patch
```

Choose `patch`, `minor`, or `major`. The workflow verifies the package, pushes the
version commit and tag together, publishes to PyPI via OIDC, and creates a GitHub Release.
