# Stage 3A: Naive_2 Read 2 Recovery and Pilot Report

**Assessment date:** 2026-12-23
**Accession:** SRR31567728
**Outcome:** Read 1 passed integrity checks. Read 2 reached the published byte size but failed both MD5 and gzip validation. The workflow stopped before paired-end validation or Salmon.

## Read 1 integrity recheck

The external Read 1 file was checked before beginning Read 2:

- Path: `[external pilot directory]/SRR31567728/SRR31567728_1.fastq.gz`
- Size: **1,565,237,139 bytes** (expected 1,565,237,139)
- MD5: `f5f575e63a3993b35b9cb4e6a4b89301` (matches ENA)
- `gzip -t`: passed (exit code 0)
- SHA-256: `8a222464ecde96319bb3759c8c4e8d4c7c9a272b7244bf20476360137085215e`

Read 1 was not modified.

## Read 2 preflight and bounded download

The Read 2 `.part` and final names were absent before transfer; approximately **23.64 GiB** was free, above the 5 GiB minimum. No file handles were found in the accession scratch directory. The first curl invocation started fresh. Later invocations used `--continue-at -` against the growing `.part` file. Each invocation used HTTP/1.1, `--connect-timeout 20`, `--max-time 300`, `Accept-Encoding: identity`, `--fail`, and `--show-error`. No automatic curl retry was enabled. Python applied 10-second inter-attempt waits and tracked sizes and free space.

The requested URL was:

```text
https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR315/028/SRR31567728/SRR31567728_2.fastq.gz
```

| Attempt | Mode | Exit | Before (bytes) | After (bytes) | Added bytes | No-growth streak | Curl stderr |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Fresh | 28 | 0 | 176,535,745 | 176,535,745 | 0 | `Operation timed out after 300003 milliseconds with 176535745 out of 1595731624 bytes received` |
| 2 | Resume | 18 | 176,535,745 | 202,103,423 | 25,567,678 | 0 | `transfer closed with 1393628201 bytes remaining to read` |
| 3 | Resume | 18 | 202,103,423 | 333,951,101 | 131,847,678 | 0 | `transfer closed with 1261780523 bytes remaining to read` |
| 4 | Resume | 28 | 333,951,101 | 559,254,779 | 225,303,678 | 0 | `Operation timed out after 300005 milliseconds with 225303678 out of 1261780523 bytes received` |
| 5 | Resume | 28 | 559,254,779 | 683,006,457 | 123,751,678 | 0 | `Operation timed out after 300002 milliseconds with 123751678 out of 1036476845 bytes received` |
| 6 | Resume | 28 | 683,006,457 | 918,198,136 | 235,191,679 | 0 | `Operation timed out after 300003 milliseconds with 235191679 out of 912725167 bytes received` |
| 7 | Resume | 28 | 918,198,136 | 1,008,037,815 | 89,839,679 | 0 | `Operation timed out after 300007 milliseconds with 89839679 out of 677533488 bytes received` |
| 8 | Resume | 18 | 1,008,037,815 | 1,106,437,493 | 98,399,678 | 0 | `transfer closed with 489294131 bytes remaining to read` |
| 9 | Resume | 18 | 1,106,437,493 | 1,107,989,171 | 1,551,678 | 0 | `transfer closed with 487742453 bytes remaining to read` |
| 10 | Resume | 18 | 1,107,989,171 | 1,183,572,849 | 75,583,678 | 0 | `transfer closed with 412158775 bytes remaining to read` |
| 11 | Resume | 7 | 1,183,572,849 | 1,183,572,849 | 0 | 1 | `Failed to connect to ftp.sra.ebi.ac.uk port 443 after 198 ms: Couldn't connect to server` |
| 12 | Resume | 52 | 1,183,572,849 | 1,183,572,849 | 0 | 2 | `Empty reply from server` |
| 13 | Resume | 18 | 1,183,572,849 | 1,195,484,527 | 11,911,678 | 0 | `transfer closed with 400247097 bytes remaining to read` |
| 14 | Resume | 18 | 1,195,484,527 | 1,205,996,205 | 10,511,678 | 0 | `transfer closed with 389735419 bytes remaining to read` |
| 15 | Resume | 28 | 1,205,996,205 | 1,347,603,883 | 141,607,678 | 0 | `Operation timed out after 300005 milliseconds with 141607678 out of 389735419 bytes received` |
| 16 | Resume | 28 | 1,347,603,883 | 1,549,219,561 | 201,615,678 | 0 | `Operation timed out after 300003 milliseconds with 201615678 out of 248127741 bytes received` |
| 17 | Resume | 18 | 1,549,219,561 | 1,553,275,240 | 4,055,679 | 0 | `transfer closed with 42456384 bytes remaining to read` |
| 18 | Resume | 0 | 1,553,275,240 | 1,595,731,624 | 42,456,384 | 0 | No stderr |

The campaign used **18 attempts** and **3,084.0 seconds** (about 51.4 minutes). Maximum consecutive no-growth attempts: **2**. The transfer loop stopped when the expected size was reached. Curl exited 0 on the final attempt.

## Read 2 validation

The external `.part` file reached exactly **1,595,731,624 bytes**, the ENA expected byte size. However:

- Expected ENA MD5: `b282d4198f3804165738054607151808`
- Observed MD5: `3c00ebd803a5593e30dc10a9d084a101` — **mismatch**
- `gzip -t`: **failed**, reporting `invalid compressed data--crc error` and `uncompress failed`
- SHA-256 of preserved `.part`: `60c4642f266563cc8e0c6a62261c8e04f5e3ee8e08acf7e4082baa4e7c4c155a`

The file is retained at:

```text
[external pilot directory]/SRR31567728/SRR31567728_2.fastq.gz.part
```

It was not renamed, deleted, or overwritten. The final Read 2 name is absent. The exact byte size and curl exit 0 do not make this file valid: checksum and gzip integrity both failed.

## Pair validation and Salmon gate

Paired-end streaming validation was **not run**, because Read 2 did not pass file-integrity checks. No record count, sequence/quality length, or mate identifier comparison is reported. Salmon configuration reconstruction and quantification were **not run**. The existing Naive_1 command metadata remains the source for the known settings (paired-end, automatic library inference, four threads, sequence- and GC-bias correction), but no Naive_2 command was run or reconstructed.

## Disk and preservation

After the transfer and validation, free disk space was **22,139,528 KiB** (about **21.11 GiB**). Read 1 remains present at the validated size and retains its recorded SHA-256. The historical repository partial remains **502,063,104 bytes** with SHA-256 `4a33fbbb1f1c22a461cd0fcd177559dd94c61f8e3b21006f4008b528cf3bf77b`. Checked Salmon index `info.json` and Naive_1 `quant.sf` hashes match prior records. No other accession, repository FASTQ, scientific output, notebook, or app file was modified; no files were staged.

## Recommendation

Naive_2 is **not ready for paired-end validation or Salmon** because Read 2 is corrupt by both ENA MD5 and gzip CRC checks. Preserve the `.part` file and stop. Do not use this file for quantification. The remaining sample downloads were not attempted.
