# Company aliases

Used by `scripts/network_map.py` to match your connections' employers to your target companies.

One line per company: the name as it appears in your target list, a colon, then other names separated by semicolons (renames, acquisitions, regional entities).
To stop a wrong match, add a line starting with `not:`.

Examples (replace with your own):
- Example Corp: Example Corporation; Example Labs; Old Example Name
- not: Example Corp Foundation
