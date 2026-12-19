---
title: 'MinerU OCR Toolchain'
date: 2026-07-30
permalink: /posts/MinerU-OCR-Toolchain/
categories: [Research]
tags:
  - Research
  - OCR
  - Document Parsing
  - MinerU
  - FastAPI
  - Python
---

Research on customizing the [MinerU](https://github.com/opendatalab/MinerU) OCR pipeline for heterogeneous case files.

The work extends the document parsing pipeline with heading detection, watermark removal, layout/recognition integrations, and a production FastAPI service while preserving customizations across upstream upgrades.

## Heading Tools

A rule-based external H1 heading detector reads MinerU `middle.json` and `model.json` outputs without re-running OCR or modifying MinerU source. It extracts text blocks, bounding boxes, page sizes, and line heights, optionally matches layout labels (`doc_title`, `paragraph_title`, etc.), and scores candidates using position, line-height ratio, width, centering, and text statistics.

- Uses explicit rules rather than an LLM; all candidates (including original title labels) are re-scored under one rule set.
- Strict and fallback tiers avoid empty headings; short-title and plain-text rescue paths handle special cases while rejecting headers, watermarks, numbered lines, and form fields.
- Outputs heading JSON, Markdown metadata, and annotated/debug PDFs for visual verification, with evaluation scripts for an OmniDocBench-mini title subset.

## PDF Preprocessing and Outputs

- Optional watermark removal, password-protected PDF handling, and target size/DPI/zoom preprocessing.
- Dual output chains: continuous Markdown for normal use and per-page structured JSON for downstream business formats.
- Chinese filenames, paths, JSON, and ZIP entries handled with Unicode-safe implementations.

## FastAPI Service

The parsing service shares request parameters across `/file_parse`, `/url_parse`, `/base64_parse`, and `/tasks`, with task polling and result endpoints plus health and GPU error routes.

- **Process isolation:** each parsing task runs in a fresh `spawn` subprocess rather than a thread; GPU parsing stages are serialized with a semaphore while the API remains concurrent.
- **Cleanup:** child process groups are created with `os.setsid()` and torn down with SIGTERM then SIGKILL on timeout, cancellation, and shutdown, followed by model cache, PDF renderer, and VRAM cleanup.
- **Security:** URL parsing only allows HTTP/HTTPS with SSRF guards; Base64 supports plain and data-URL input with suffix inference.

## Integrations and Upgrade Kit

- Layout and recognition integrations include pp_doclayout, MMOCR, and handwriting-detection variants, plus batch analysis and speed benchmarking.
- The MinerU 3.4.4 migration specification documents API invariants, per-task process isolation, output contracts, visualization, and heading tools, backed by regression tests for custom API features.
- Validated on Linux/AMD with automated tests and memory benchmarks: peak parsing process RSS around 2.5 GiB and VRAM returning to baseline after each task.

The work lives in a private lab repository.
