# Awesome Rattle [![Awesome](https://awesome.re/badge-flat.svg)](https://awesome.re)

A curated guide to Rattle, Anthropic’s Rust-like research language for programs with machine-checked contracts.

[![Libraries: 47](https://img.shields.io/badge/libraries-47-0969da)](#libraries)
[![Result proofs: 40 of 47 libraries](https://img.shields.io/badge/result_proofs-40_of_47-1a7f37)](#proof-coverage)
[![Rattle GitHub stars](https://img.shields.io/github/stars/anthropics/rattle?label=Rattle%20stars)](https://github.com/anthropics/rattle)

## Contents

- [Start here](#start-here)
- [Examples and applications](#examples-and-applications)
- [Proof coverage](#proof-coverage)
- [Libraries](#libraries)
  - [Post-quantum cryptography](#post-quantum-cryptography)
  - [Cryptography and randomness](#cryptography-and-randomness)
  - [Checksums and fast hashes](#checksums-and-fast-hashes)
  - [Collections](#collections)
  - [Text and search](#text-and-search)
  - [Numbers and formats](#numbers-and-formats)
- [Contributing](#contributing)

## Start here

- [Rattle](https://github.com/anthropics/rattle) — Official repository for the compiler, standard library, AnTT proof assistant, and x86 model. Anthropic describes the project as a research preview.
- [Compiler setup](https://github.com/anthropics/rattle/blob/main/rattle/README.md) — Build the toolchain and run your first program.
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md) — Learn to write contracts, express invariants, and prove a function’s behavior.
- [Language reference](https://github.com/anthropics/rattle/blob/main/rattle/docs/REFERENCE.md) — Look up syntax and contract rules while writing Rattle.
- [AnTT primer](https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md) — Learn the proof language used in Rattle contracts.

## Examples and applications

- [Expression compiler](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md) — A small official example that proves compilation to x86 preserves the meaning of source expressions.
- [Zlib compression](https://github.com/anthropics/rattle/blob/main/rattle/examples/zlib/README.md) — An official example of proving compression and decompression against a format specification.
- [eth-rattle](https://github.com/jiayaoqijia/eth-rattle) — Ethereum execution prototype with proofs scoped to absence of undefined behavior.
- [llm.rattle](https://github.com/bruce3401/llm.rattle) — Small Llama inference engine with memory-safety proofs and a proved INT8 dot-product routine.
- [Rattle Solana Client](https://github.com/RattleSolana/Rattle-Solana-Client) — Early Solana client prototype with cluster discovery and a published verification roadmap.

## Proof coverage

Proof classifications are reported by [PQ Tracker (pqtracker.xyz)](https://pqtracker.xyz/rattle/) for the 47 library ports below. PQ Tracker compared the classifications with the repositories on 21 Dec 2026 without rebuilding the proofs. The counts describe the coverage of the stated specifications.

| Scope | Libraries | What the label covers |
| --- | ---: | --- |
| Results | 40 (85%) | Proofs specify the outputs of the main functions. |
| Partial results | 4 (9%) | Output proofs cover some main functions. |
| Properties | 1 (2%) | Proofs establish selected properties, such as value bounds or freedom from data races. |
| Memory safety | 2 (4%) | Proofs cover memory safety under the toolchain’s model. |

## Libraries

### Post-quantum cryptography

| Project | What it does | Proof scope |
| --- | --- | --- |
| [leanVM-rattle](https://github.com/jiayaoqijia/leanVM-rattle) | Port of Ethereum’s leanVM stack for aggregating post-quantum signatures. | Memory safety |
| [pqc-rattle](https://github.com/jiayaoqijia/pqc-rattle) | Post-quantum key encapsulation and signatures, including ML-KEM, ML-DSA, and SLH-DSA. | Memory safety |

### Cryptography and randomness

| Project | What it does | Proof scope |
| --- | --- | --- |
| [blake3-rattle](https://github.com/jiayaoqijia/blake3-rattle) | BLAKE3 digests and keyed hashing. | Results |
| [chacha20-rattle](https://github.com/jiayaoqijia/chacha20-rattle) | ChaCha20 and XChaCha20 stream ciphers. | Results |
| [ed25519-dalek-rattle](https://github.com/jiayaoqijia/ed25519-dalek-rattle) | Ed25519 signing and verification with the Rust crate’s API. | Results |
| [getrandom-rattle](https://github.com/jiayaoqijia/getrandom-rattle) | Fills byte buffers with randomness supplied by Linux. | Results |
| [md-5-rattle](https://github.com/jiayaoqijia/md-5-rattle) | MD5 digests for compatibility with legacy formats. | Results |
| [openssl-rattle](https://github.com/jiayaoqijia/openssl-rattle) | OpenSSL primitives with result proofs for selected hashes, MACs, key derivation functions, and authenticated ciphers. | Partial results |
| [sha1-rattle](https://github.com/jiayaoqijia/sha1-rattle) | SHA-1 digests for compatibility with legacy formats. | Results |
| [siphasher-rattle](https://github.com/jiayaoqijia/siphasher-rattle) | SipHash-1-3 and SipHash-2-4 for keyed hashing. | Results |
| [zeroize-rattle](https://github.com/jiayaoqijia/zeroize-rattle) | In-place clearing of sensitive values, with tests for write retention. | Partial results |

### Checksums and fast hashes

| Project | What it does | Proof scope |
| --- | --- | --- |
| [adler2-rattle](https://github.com/jiayaoqijia/adler2-rattle) | Incremental Adler-32 checksums for zlib data. | Results |
| [crc32fast-rattle](https://github.com/jiayaoqijia/crc32fast-rattle) | CRC-32 checksums for formats such as gzip and ZIP. | Results |
| [fnv-rattle](https://github.com/jiayaoqijia/fnv-rattle) | FNV-1a hashing and hash-map adapters. | Results |
| [foldhash-rattle](https://github.com/jiayaoqijia/foldhash-rattle) | Fast, seeded hashing for hash-map keys. | Results |
| [rustc-hash-rattle](https://github.com/jiayaoqijia/rustc-hash-rattle) | Fx hashing, as used by the Rust compiler. | Results |

### Collections

| Project | What it does | Proof scope |
| --- | --- | --- |
| [arrayvec-rattle](https://github.com/jiayaoqijia/arrayvec-rattle) | Fixed-capacity vectors and strings backed by arrays. | Results |
| [bytes-rattle](https://github.com/jiayaoqijia/bytes-rattle) | Shared byte buffers and cursor-style reads and writes. | Results |
| [either-rattle](https://github.com/jiayaoqijia/either-rattle) | An enum for values that can take one of two types. | Results |
| [fixedbitset-rattle](https://github.com/jiayaoqijia/fixedbitset-rattle) | Compact sets of integer indices stored as bits. | Results |
| [indexmap-rattle](https://github.com/jiayaoqijia/indexmap-rattle) | Hash maps and sets that preserve insertion order. | Results |
| [lru-rattle](https://github.com/jiayaoqijia/lru-rattle) | A bounded cache that evicts the least recently used item. | Results |
| [once_cell-rattle](https://github.com/jiayaoqijia/once_cell-rattle) | Write-once cells and values initialized on first use. | Properties |
| [slab-rattle](https://github.com/jiayaoqijia/slab-rattle) | Slot-based storage with stable keys for live entries. | Results |
| [smallvec-rattle](https://github.com/jiayaoqijia/smallvec-rattle) | Vectors that store short sequences inline and spill to the heap as they grow. | Results |

### Text and search

| Project | What it does | Proof scope |
| --- | --- | --- |
| [aho-corasick-rattle](https://github.com/jiayaoqijia/aho-corasick-rattle) | Search for multiple patterns in a single pass. | Results |
| [heck-rattle](https://github.com/jiayaoqijia/heck-rattle) | Unicode-aware conversion between naming styles such as snake_case and CamelCase. | Results |
| [idna-rattle](https://github.com/jiayaoqijia/idna-rattle) | Punycode conversion and DNS length checks. | Partial results |
| [memchr-rattle](https://github.com/jiayaoqijia/memchr-rattle) | SIMD-accelerated search for bytes and substrings. | Results |
| [strsim-rattle](https://github.com/jiayaoqijia/strsim-rattle) | Levenshtein and Damerau–Levenshtein edit distances. | Results |
| [unicode-ident-rattle](https://github.com/jiayaoqijia/unicode-ident-rattle) | Unicode rules for characters that begin or continue identifiers. | Results |
| [unicode-normalization-rattle](https://github.com/jiayaoqijia/unicode-normalization-rattle) | Canonical and compatibility normalization for Unicode strings. | Results |
| [utf8parse-rattle](https://github.com/jiayaoqijia/utf8parse-rattle) | Incremental UTF-8 decoding one byte at a time. | Results |

### Numbers and formats

| Project | What it does | Proof scope |
| --- | --- | --- |
| [base64-rattle](https://github.com/jiayaoqijia/base64-rattle) | SIMD Base64 encoding and decoding. | Results |
| [byteorder-rattle](https://github.com/jiayaoqijia/byteorder-rattle) | Read and write integers in big-endian or little-endian byte order. | Results |
| [form_urlencoded-rattle](https://github.com/jiayaoqijia/form_urlencoded-rattle) | Parse and serialize URL-encoded form fields. | Results |
| [hex-rattle](https://github.com/jiayaoqijia/hex-rattle) | Hexadecimal encoding and decoding with SIMD support. | Results |
| [httpdate-rattle](https://github.com/jiayaoqijia/httpdate-rattle) | Parse and format timestamps used in HTTP headers. | Results |
| [itoa-rattle](https://github.com/jiayaoqijia/itoa-rattle) | Format integers as decimal text. | Results |
| [leb128-rattle](https://github.com/jiayaoqijia/leb128-rattle) | Encode and decode variable-length integers in LEB128. | Results |
| [num-bigint-rattle](https://github.com/jiayaoqijia/num-bigint-rattle) | Arbitrary-precision integer arithmetic. | Results |
| [num-traits-rattle](https://github.com/jiayaoqijia/num-traits-rattle) | Numeric traits for primitive and wrapping integers. | Partial results |
| [percent-encoding-rattle](https://github.com/jiayaoqijia/percent-encoding-rattle) | Percent-escape and unescape URL bytes. | Results |
| [rand_core-rattle](https://github.com/jiayaoqijia/rand_core-rattle) | Random-generator traits, seed expansion, and block buffering. | Results |
| [semver-rattle](https://github.com/jiayaoqijia/semver-rattle) | Semantic versions and Cargo-style version constraints. | Results |
| [uuid-rattle](https://github.com/jiayaoqijia/uuid-rattle) | UUID handling based on RFC 9562. | Results |
| [zmij-rattle](https://github.com/jiayaoqijia/zmij-rattle) | Format floating-point numbers as the shortest decimal strings that round-trip. | Results |

## Contributing

Open a pull request with the project link and one sentence explaining when someone would use it. For proof claims, link to the relevant specification or proof notes and name the property and implementation it covers.
