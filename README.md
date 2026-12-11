# transfer-integrity-check

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Verify whether two local files match by comparing streaming SHA-256 hashes and byte counts.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Two stable regular files |
| Output | Matching status, sizes and digests |
| Limits | Does not authenticate file provenance; hashes may be sensitive. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py source.bin destination.bin
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Backup #FileIntegrity #Python #Sha256 #Storage #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Compare two regular files with streaming SHA-256 and byte counts, without reporting file names or locations.

## Usage (Python 3.10+)

```sh
python tool.py source.bin destination.bin
python -m unittest -v
```

Read-only verification for stable files. Results contain sizes and SHA-256 digests, not paths. A digest is not proof of provenance and can identify known content; review it before publishing. Files should not be modified during comparison. The command exits with 0 for matching files, 1 for different files, and 2 for unreadable or invalid input.

## License
MIT. See LICENSE.
