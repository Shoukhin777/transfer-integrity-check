# transfer-integrity-check

Created and owned by Shoukhin.

Compare two regular files with streaming SHA-256 and byte counts, without reporting file names or locations.

## Usage (Python 3.10+)

```sh
python tool.py source.bin destination.bin
python -m unittest -v
```

Read-only verification for stable files. Results contain sizes and SHA-256 digests, not paths. A digest is not proof of provenance and can identify known content; review it before publishing. Files should not be modified during comparison. The command exits with 0 for matching files, 1 for different files, and 2 for unreadable or invalid input.

## License
MIT. See LICENSE.
