<h1 align="center">Awesome Rattle</h1>

<p align="center">A curated guide to Rattle, Anthropic’s Rust-like research language for programs with machine-checked contracts.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge-flat.svg" alt="Awesome"></a>
  <a href="#libraries"><img src="https://img.shields.io/badge/libraries-47-0969da" alt="Libraries: 47"></a>
  <a href="#proof-coverage"><img src="https://img.shields.io/badge/main_outputs_proved-40_of_47-1a7f37" alt="Main outputs proved in 40 of 47 libraries"></a>
</p>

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

The **What’s proved** column tells you what the proofs cover for each library. For example, a checksum library can prove that it returns the expected checksum for every input, or it can prove that it reads the input safely.

| Label | Libraries | What it means |
| --- | ---: | --- |
| Main outputs | 40 (85%) | Proofs cover what every main function returns. |
| Some outputs | 4 (9%) | Proofs cover what some main functions return. |
| Specific guarantees | 1 (2%) | Proofs cover particular rules, such as avoiding data races. |
| Memory safety | 2 (4%) | Proofs cover safe memory access, such as staying within array bounds. |

Counts reflect the classifications from [PQ Tracker (pqtracker.xyz)](https://pqtracker.xyz/rattle/) as of 21 Dec 2026. PQ Tracker compared the classifications with the repositories without rebuilding the proofs.

## Libraries

### Post-quantum cryptography

| Project | What it does | What’s proved |
| --- | --- | --- |
| [leanVM-rattle](https://github.com/jiayaoqijia/leanVM-rattle) | Port of Ethereum’s leanVM stack for aggregating post-quantum signatures. | Memory safety |
| [pqc-rattle](https://github.com/jiayaoqijia/pqc-rattle) | Post-quantum key encapsulation and signatures, including ML-KEM, ML-DSA, and SLH-DSA. | Memory safety |

### Cryptography and randomness

| Project | What it does | What’s proved |
| --- | --- | --- |
| [blake3-rattle](https://github.com/jiayaoqijia/blake3-rattle) | BLAKE3 digests and keyed hashing. | Main outputs |
| [chacha20-rattle](https://github.com/jiayaoqijia/chacha20-rattle) | ChaCha20 and XChaCha20 stream ciphers. | Main outputs |
| [ed25519-dalek-rattle](https://github.com/jiayaoqijia/ed25519-dalek-rattle) | Ed25519 signing and verification with the Rust crate’s API. | Main outputs |
| [getrandom-rattle](https://github.com/jiayaoqijia/getrandom-rattle) | Fills byte buffers with randomness supplied by Linux. | Main outputs |
| [md-5-rattle](https://github.com/jiayaoqijia/md-5-rattle) | MD5 digests for compatibility with legacy formats. | Main outputs |
| [openssl-rattle](https://github.com/jiayaoqijia/openssl-rattle) | OpenSSL primitives with result proofs for selected hashes, MACs, key derivation functions, and authenticated ciphers. | Some outputs |
| [sha1-rattle](https://github.com/jiayaoqijia/sha1-rattle) | SHA-1 digests for compatibility with legacy formats. | Main outputs |
| [siphasher-rattle](https://github.com/jiayaoqijia/siphasher-rattle) | SipHash-1-3 and SipHash-2-4 for keyed hashing. | Main outputs |
| [zeroize-rattle](https://github.com/jiayaoqijia/zeroize-rattle) | In-place clearing of sensitive values, with tests for write retention. | Some outputs |

### Checksums and fast hashes

| Project | What it does | What’s proved |
| --- | --- | --- |
| [adler2-rattle](https://github.com/jiayaoqijia/adler2-rattle) | Incremental Adler-32 checksums for zlib data. | Main outputs |
| [crc32fast-rattle](https://github.com/jiayaoqijia/crc32fast-rattle) | CRC-32 checksums for formats such as gzip and ZIP. | Main outputs |
| [fnv-rattle](https://github.com/jiayaoqijia/fnv-rattle) | FNV-1a hashing and hash-map adapters. | Main outputs |
| [foldhash-rattle](https://github.com/jiayaoqijia/foldhash-rattle) | Fast, seeded hashing for hash-map keys. | Main outputs |
| [rustc-hash-rattle](https://github.com/jiayaoqijia/rustc-hash-rattle) | Fx hashing, as used by the Rust compiler. | Main outputs |

### Collections

| Project | What it does | What’s proved |
| --- | --- | --- |
| [arrayvec-rattle](https://github.com/jiayaoqijia/arrayvec-rattle) | Fixed-capacity vectors and strings backed by arrays. | Main outputs |
| [bytes-rattle](https://github.com/jiayaoqijia/bytes-rattle) | Shared byte buffers and cursor-style reads and writes. | Main outputs |
| [either-rattle](https://github.com/jiayaoqijia/either-rattle) | An enum for values that can take one of two types. | Main outputs |
| [fixedbitset-rattle](https://github.com/jiayaoqijia/fixedbitset-rattle) | Compact sets of integer indices stored as bits. | Main outputs |
| [indexmap-rattle](https://github.com/jiayaoqijia/indexmap-rattle) | Hash maps and sets that preserve insertion order. | Main outputs |
| [lru-rattle](https://github.com/jiayaoqijia/lru-rattle) | A bounded cache that evicts the least recently used item. | Main outputs |
| [once_cell-rattle](https://github.com/jiayaoqijia/once_cell-rattle) | Write-once cells and values initialized on first use. | Specific guarantees |
| [slab-rattle](https://github.com/jiayaoqijia/slab-rattle) | Slot-based storage with stable keys for live entries. | Main outputs |
| [smallvec-rattle](https://github.com/jiayaoqijia/smallvec-rattle) | Vectors that store short sequences inline and spill to the heap as they grow. | Main outputs |

### Text and search

| Project | What it does | What’s proved |
| --- | --- | --- |
| [aho-corasick-rattle](https://github.com/jiayaoqijia/aho-corasick-rattle) | Search for multiple patterns in a single pass. | Main outputs |
| [heck-rattle](https://github.com/jiayaoqijia/heck-rattle) | Unicode-aware conversion between naming styles such as snake_case and CamelCase. | Main outputs |
| [idna-rattle](https://github.com/jiayaoqijia/idna-rattle) | Punycode conversion and DNS length checks. | Some outputs |
| [memchr-rattle](https://github.com/jiayaoqijia/memchr-rattle) | SIMD-accelerated search for bytes and substrings. | Main outputs |
| [strsim-rattle](https://github.com/jiayaoqijia/strsim-rattle) | Levenshtein and Damerau–Levenshtein edit distances. | Main outputs |
| [unicode-ident-rattle](https://github.com/jiayaoqijia/unicode-ident-rattle) | Unicode rules for characters that begin or continue identifiers. | Main outputs |
| [unicode-normalization-rattle](https://github.com/jiayaoqijia/unicode-normalization-rattle) | Canonical and compatibility normalization for Unicode strings. | Main outputs |
| [utf8parse-rattle](https://github.com/jiayaoqijia/utf8parse-rattle) | Incremental UTF-8 decoding one byte at a time. | Main outputs |

### Numbers and formats

| Project | What it does | What’s proved |
| --- | --- | --- |
| [base64-rattle](https://github.com/jiayaoqijia/base64-rattle) | SIMD Base64 encoding and decoding. | Main outputs |
| [byteorder-rattle](https://github.com/jiayaoqijia/byteorder-rattle) | Read and write integers in big-endian or little-endian byte order. | Main outputs |
| [form_urlencoded-rattle](https://github.com/jiayaoqijia/form_urlencoded-rattle) | Parse and serialize URL-encoded form fields. | Main outputs |
| [hex-rattle](https://github.com/jiayaoqijia/hex-rattle) | Hexadecimal encoding and decoding with SIMD support. | Main outputs |
| [httpdate-rattle](https://github.com/jiayaoqijia/httpdate-rattle) | Parse and format timestamps used in HTTP headers. | Main outputs |
| [itoa-rattle](https://github.com/jiayaoqijia/itoa-rattle) | Format integers as decimal text. | Main outputs |
| [leb128-rattle](https://github.com/jiayaoqijia/leb128-rattle) | Encode and decode variable-length integers in LEB128. | Main outputs |
| [num-bigint-rattle](https://github.com/jiayaoqijia/num-bigint-rattle) | Arbitrary-precision integer arithmetic. | Main outputs |
| [num-traits-rattle](https://github.com/jiayaoqijia/num-traits-rattle) | Numeric traits for primitive and wrapping integers. | Some outputs |
| [percent-encoding-rattle](https://github.com/jiayaoqijia/percent-encoding-rattle) | Percent-escape and unescape URL bytes. | Main outputs |
| [rand_core-rattle](https://github.com/jiayaoqijia/rand_core-rattle) | Random-generator traits, seed expansion, and block buffering. | Main outputs |
| [semver-rattle](https://github.com/jiayaoqijia/semver-rattle) | Semantic versions and Cargo-style version constraints. | Main outputs |
| [uuid-rattle](https://github.com/jiayaoqijia/uuid-rattle) | UUID handling based on RFC 9562. | Main outputs |
| [zmij-rattle](https://github.com/jiayaoqijia/zmij-rattle) | Format floating-point numbers as the shortest decimal strings that round-trip. | Main outputs |

## Contributing

Open a pull request with the project link and one sentence explaining when someone would use it. For proof claims, link to the relevant specification or proof notes and name the property and implementation it covers.
