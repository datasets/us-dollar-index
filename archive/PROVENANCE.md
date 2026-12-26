# Provenance

`h10-dollar-indexes.csv.gz` (sha256 4aa7e9afd36e5882673656dfe939d12eb26a028440064842655be5f868eb8365): the three nominal daily dollar indexes (JRXWTFB_N.B, JRXWTFN_N.B, JRXWTFO_N.B), full history, taken from the XML file on the Federal Reserve Board's H.10 release page, https://www.federalreserve.gov/releases/h10/data/FRB_h10_xml.zip, and kept here as a small table. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. The exact address is in `scripts/build.py`. It is a snapshot; the scheduled job updates `data/` only.

Licence (https://www.federalreserve.gov/disclaimer.htm): "Unless otherwise indicated, information on Board's website is in the public domain and may be copied and distributed without permission. Please cite to the Board as the source of the information."

Changes made: three columns renamed and holidays (ND) dropped. No value altered. The Fed's file says "1997_Jan_100", an old label: the figures average 100 in January 2006, as the Board's technical notes say. The names Major and OITP in the file are old names for the advanced and emerging economies indexes.
