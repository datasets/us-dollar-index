# Provenance

`h10-dollar-indexes.csv.gz` (sha256 ca5b6f609021450beae05ccc410a62157b599ec954806e2069a19d4b06858d98): the Federal Reserve Board's Data Download Program, release H.10, the package of three nominal daily dollar indexes (JRXWTFB_N.B, JRXWTFN_N.B, JRXWTFO_N.B), full history. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. The exact address is in `scripts/build.py`. It is a snapshot; the scheduled job updates `data/` only.

Licence (https://www.federalreserve.gov/disclaimer.htm): "Unless otherwise indicated, information on Board's website is in the public domain and may be copied and distributed without permission. Please cite to the Board as the source of the information."

Changes made: three columns renamed and holidays (ND) dropped. No value altered. The file's own heading says "1997_Jan_100", an old label: the figures average 100 in January 2006, as the Board's technical notes say. The names Major and OITP in the file are old names for the advanced and emerging economies indexes.
