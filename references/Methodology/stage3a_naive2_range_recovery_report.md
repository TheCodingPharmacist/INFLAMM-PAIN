# Stage 3A: Naive_2 Read 2 Range Recovery Report

**Assessment date:** 2026-12-23
**Accession:** SRR31567728
**Outcome:** The explicit range preflight passed, but chunk 01 failed all three allowed attempts. No assembled candidate, paired-end validation, or Salmon quantification was performed.

## Preflight and preservation

- Free disk before range testing: 22,077,164 KiB (about 21.05 GiB), above the 5 GiB threshold.
- Read 1 was present at 1,565,237,139 bytes. ENA MD5 was `f5f575e63a3993b35b9cb4e6a4b89301`; gzip test passed; SHA-256 was `8a222464ecde96319bb3759c8c4e8d4c7c9a272b7244bf20476360137085215e`.
- The previous invalid Read 2 remained at 1,595,731,624 bytes with SHA-256 `60c4642f266563cc8e0c6a62261c8e04f5e3ee8e08acf7e4082baa4e7c4c155a`. It was not modified or used as an input.
- The recovery directory, assembly candidate, and final Read 2 filename were absent before testing.
- No active transfer file handle was found.
- No Stage 3B, Stage 4, Stage 5, notebook, application, Salmon index, or Naive_1 file was modified.

## 32 MiB HTTP Range preflight

A single direct HTTP/1.1 GET requested `Range: bytes=0-33554431`, with `Accept-Encoding: identity`, a 20-second connection timeout and 300-second total timeout. Output was written to a separate file outside the repository:

`[external temporary directory]/SRR31567728_R2_range_test.bin`

- Curl exit: 0
- HTTP status: 206 Partial Content
- Content-Range: `bytes 0-33554431/1595731624`
- Content-Length: 33,554,432 bytes
- Actual body: 33,554,432 bytes
- Content-Encoding: absent (no unexpected encoding)
- Result: **Pass**

The test file was retained. No full FASTQ request was made during this preflight.

## Chunk recovery result

The new external directory `[external pilot directory]/SRR31567728/R2_range_chunks/` was created after the preflight passed. Chunk size was 33,554,432 bytes; 48 chunks were planned. Requests were sequential, each with an exact Range header and at most three attempts.

### Attempt log for chunk 01

Requested range: `bytes=0-33554431`; expected 33,554,432 bytes.

| Attempt | Curl exit | HTTP status | Content-Range | Content-Length | Bytes retained | Result |
|---:|---:|---:|---|---:|---:|---|
| 1 | 18 | 206 | `bytes 0-33554431/1595731624` | 33,554,432 | 7,135,690 | Truncated; curl reported 26,418,742 bytes remaining |
| 2 | 28 | No HTTP response | None | None | 0 | SSL connection timeout |
| 3 | 18 | 206 | `bytes 0-33554431/1595731624` | 33,554,432 | 23,847,690 | Truncated; curl reported 9,706,742 bytes remaining |

The two HTTP responses had the correct range and no content encoding, but neither delivered the complete chunk. The timeout attempt returned no headers or body. The three attempt files were retained separately. No chunk passed full response-byte validation. The campaign stopped after three consecutive failed attempts; no retry beyond that limit was made.

### Planned chunk offsets and validation status

| Chunk | Byte range (inclusive) | Expected bytes | Status |
|---:|---:|---:|---|
| 01 | 0–33554431 | 33554432 | Tried 3 times; none validated |
| 02 | 33554432–67108863 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 03 | 67108864–100663295 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 04 | 100663296–134217727 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 05 | 134217728–167772159 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 06 | 167772160–201326591 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 07 | 201326592–234881023 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 08 | 234881024–268435455 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 09 | 268435456–301989887 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 10 | 301989888–335544319 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 11 | 335544320–369098751 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 12 | 369098752–402653183 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 13 | 402653184–436207615 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 14 | 436207616–469762047 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 15 | 469762048–503316479 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 16 | 503316480–536870911 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 17 | 536870912–570425343 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 18 | 570425344–603979775 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 19 | 603979776–637534207 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 20 | 637534208–671088639 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 21 | 671088640–704643071 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 22 | 704643072–738197503 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 23 | 738197504–771751935 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 24 | 771751936–805306367 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 25 | 805306368–838860799 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 26 | 838860800–872415231 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 27 | 872415232–905969663 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 28 | 905969664–939524095 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 29 | 939524096–973078527 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 30 | 973078528–1006632959 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 31 | 1006632960–1040187391 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 32 | 1040187392–1073741823 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 33 | 1073741824–1107296255 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 34 | 1107296256–1140850687 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 35 | 1140850688–1174405119 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 36 | 1174405120–1207959551 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 37 | 1207959552–1241513983 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 38 | 1241513984–1275068415 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 39 | 1275068416–1308622847 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 40 | 1308622848–1342177279 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 41 | 1342177280–1375731711 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 42 | 1375731712–1409286143 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 43 | 1409286144–1442840575 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 44 | 1442840576–1476395007 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 45 | 1476395008–1509949439 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 46 | 1509949440–1543503871 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 47 | 1543503872–1577058303 | 33554432 | Not attempted; stopped after chunk 01 failed |
| 48 | 1577058304–1595731623 | 18673320 | Not attempted; stopped after chunk 01 failed |

Chunk 01 is the only range attempted. Chunks 02–48 were not requested. Their listed offsets are the planned ranges; no status or validation is implied for unrequested ranges.

## Assembly and downstream gates

- Validated chunks: **0 of 48**.
- Assembly candidate `SRR31567728_2.range_recovered.fastq.gz.part`: **not created**.
- Final `SRR31567728_2.fastq.gz`: **not created**.
- The earlier corrupted Read 2 `.part` file remains intact and separate.
- Whole-file MD5, gzip, and SHA-256 checks: **not applicable**, because no candidate was assembled.
- Paired-end streaming validation: **not run**.
- Salmon configuration inspection/quantification: **not run**.

## Final storage and preservation

Final free space was **22,034,488 KiB** (about **21.01 GiB**). Read 1 remains unchanged and validated. The original corrupted Read 2 size and SHA-256 remained unchanged. The repository’s historical partial FASTQ, Salmon index, and Naive_1 quantification hashes matched their prior recorded values. No Read 2 final file exists.

## Recommendation

Read 2 remains unrecovered. Do not use the corrupted original or the two incomplete chunk attempt files for quantification. Preserve all recovery artifacts and stop; paired-end validation and Salmon must wait until a complete Read 2 candidate passes its ENA MD5 and gzip checks.
