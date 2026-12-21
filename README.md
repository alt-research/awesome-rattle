<h1 align="center">Awesome Rattle</h1>

<p align="center">A curated guide to Rattle, Anthropic’s Rust-like research language for programs with machine-checked contracts.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge-flat.svg" alt="Awesome"></a>
  <a href="#libraries"><img src="https://img.shields.io/badge/libraries-58-0969da" alt="Libraries: 58"></a>
  <a href="#proof-coverage"><img src="https://img.shields.io/badge/core_behavior_proved-48_of_58-1a7f37" alt="Core behavior proved in 48 of 58 libraries"></a>
</p>

<p align="center"><a href="https://rattle.to/">Browse the website</a> · <a href="https://github.com/alt-research/awesome-rattle/issues/new?template=01-request-inclusion.yml">Request project inclusion</a></p>

## Contents

- [Start here](#start-here)
- [Tools](#tools)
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
- [License](#license)

## Start here

Read the guide’s [`max` contract](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md#contracts) to see how a function promises to return the larger number. For a first build, set up the compiler on x86-64 Linux and follow the [expression compiler demo](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md). Try changing the input expression and compare the executable’s output with what the expression means.

- [Rattle](https://github.com/anthropics/rattle) — Official repository for the compiler, standard library, AnTT proof assistant, and x86 model. Anthropic describes the project as a research preview.
- [Compiler setup](https://github.com/anthropics/rattle/blob/main/rattle/README.md) — Build the toolchain and run your first program.
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md) — Learn to write contracts, express invariants, and prove a function’s behavior.
- [Language reference](https://github.com/anthropics/rattle/blob/main/rattle/docs/REFERENCE.md) — Look up syntax and contract rules while writing Rattle.
- [AnTT primer](https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md) — Learn the proof language used in Rattle contracts.
- [Rattlify](https://github.com/HiradEmami/rattlify) — Interactive lessons and puzzles for learning to read and write contracts in a browser.

## Tools

- [rattle-arm](https://github.com/jiayaoqijia/rattle-arm) — Port of Rattle to Apple silicon Macs and Linux on ARM. Its proofs stop at MIR, the compiler’s intermediate code, and don’t cover the ARM executable.
- [rattle-lsp](https://github.com/Maokami/rattle-lsp) — Neovim integration for jumping from Rattle contracts to AnTT definitions and inspecting proof goals.
- [Rattle Toolchain](https://github.com/ngomes82/rattle-toolchain) — Docker build recipe for Rattle and AnTT on Linux amd64.
- [rattle-wasm](https://github.com/RattleNative/rattle-wasm) — Experimental WebAssembly backend for selected Rattle functions, with an SDK and Cloudflare Workers examples.
- [rtly](https://github.com/rattlery/rtly) — Installs and publishes Rattle packages and checks them against the Rattlery registry’s signed log.
- [Sidewinder](https://github.com/MacHatter1/rattle-debug) — Local viewer for failed proof goals, compiler diagnostics, and the assumptions in scope.

## Examples and applications

- [Expression compiler](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md) — A small official example that proves compilation to x86 preserves the meaning of source expressions.
- [Zlib compression](https://github.com/anthropics/rattle/blob/main/rattle/examples/zlib/README.md) — An official example of proving compression and decompression against a format specification.
- [discv5-rattle](https://github.com/jiayaoqijia/discv5-rattle) — Ethereum node discovery with proofs that the executable avoids panics and undefined behavior. Protocol compatibility is tested against specification vectors and other clients.
- [eth-cl-rattle](https://github.com/jiayaoqijia/eth-cl-rattle) — Ethereum consensus rules, proved free of panics and undefined behavior. Agreement with Ethereum’s specification is tested, not proved.
- [eth-rattle](https://github.com/jiayaoqijia/eth-rattle) — Ethereum execution prototype with proofs scoped to absence of undefined behavior.
- [evm-rattle](https://github.com/jiayaoqijia/evm-rattle) — Ethereum Virtual Machine whose opcodes are proved to follow a written specification. Its pairing and BLS12-381 contracts are tested, not proved.
- [Keratine](https://github.com/benelog/keratine) — Web framework written in Rattle, with routing, templates, and database adapters.
- [llm.rattle](https://github.com/bruce3401/llm.rattle) — Small Llama inference engine with memory-safety proofs and a proved INT8 dot-product routine.
- [rattle-python](https://github.com/kadaliao/rattle-python) — Python interpreter and typed-subset compiler with memory-safety proofs.
- [Rattle Solana Client](https://github.com/RattleSolana/Rattle-Solana-Client) — Early Solana client prototype with cluster discovery and a published verification roadmap.
- [RattleSQL](https://github.com/RattleSQL/RattleSQL) — Database prototype that reads SQLite snapshots and runs a subset of `SELECT` queries.
- [Sculta](https://github.com/ShuaixinHuang/sculta-rattle) — Parametric 3D modeling toolkit with Rattle geometry code and an offline model viewer.

## Proof coverage

The label next to each library summarizes what its proofs cover. For example, a checksum library can prove that it returns the expected checksum for every input, or it can prove that it reads the input safely.

- **Core behavior proved**\
  **48 libraries (83%)** — The proofs show that each core function returns the result its specification defines.
- **Some results proved**\
  **7 libraries (12%)** — The proofs show that some core functions return the results their specifications define.
- **Specific guarantees**\
  **1 library (2%)** — Proofs cover particular rules, such as avoiding data races.
- **Memory safety**\
  **2 libraries (3%)** — Proofs cover safe memory access, such as staying within array bounds.

Counts reflect the classifications from [PQ Tracker (pqtracker.xyz)](https://pqtracker.xyz/rattle/) as of 21 Dec 2026. PQ Tracker compared the classifications with the repositories without rebuilding the proofs. The labels for these libraries come from their own proof notes: [bls12_381-rattle](https://github.com/jiayaoqijia/bls12_381-rattle/blob/main/SOUNDNESS.md), [bs58-rattle](https://github.com/jiayaoqijia/bs58-rattle/blob/main/SOUNDNESS.md), [c-kzg-rattle](https://github.com/jiayaoqijia/c-kzg-rattle/blob/main/SOUNDNESS.md), [k256-rattle](https://github.com/jiayaoqijia/k256-rattle/blob/main/SOUNDNESS.md), [rattle-protobuf](https://github.com/IbraheemNofal/rattle-protobuf#proofs-vs-unit-tests), [ripemd-rattle](https://github.com/jiayaoqijia/ripemd-rattle/blob/main/SOUNDNESS.md), [scrypt-rattle](https://github.com/jiayaoqijia/scrypt-rattle/blob/main/SOUNDNESS.md), [snap-rattle](https://github.com/jiayaoqijia/snap-rattle/blob/main/SOUNDNESS.md), [tiny-keccak-rattle](https://github.com/jiayaoqijia/tiny-keccak-rattle/blob/main/SOUNDNESS.md), [tinyvec-rattle](https://github.com/jiayaoqijia/tinyvec-rattle/blob/main/SOUNDNESS.md) and [x25519-dalek-rattle](https://github.com/jiayaoqijia/x25519-dalek-rattle/blob/main/SOUNDNESS.md).

## Libraries

### Post-quantum cryptography

| Library | Details |
| --- | --- |
| [leanVM-rattle](https://github.com/jiayaoqijia/leanVM-rattle) | Port of Ethereum’s leanVM stack for aggregating post-quantum signatures. (*Memory safety*) |
| [pqc-rattle](https://github.com/jiayaoqijia/pqc-rattle) | Post-quantum key encapsulation and signatures, including ML-KEM, ML-DSA, and SLH-DSA. (*Memory safety*) |

### Cryptography and randomness

| Library | Details |
| --- | --- |
| [blake3-rattle](https://github.com/jiayaoqijia/blake3-rattle) | BLAKE3 digests and keyed hashing. (*Core behavior proved*) |
| [bls12_381-rattle](https://github.com/jiayaoqijia/bls12_381-rattle) | BLS12-381 curve, pairing, and signatures for Ethereum, with proofs for the field arithmetic. Not constant-time. (*Some results proved*) |
| [c-kzg-rattle](https://github.com/jiayaoqijia/c-kzg-rattle) | KZG commitments and proofs for Ethereum blobs and cells, with proofs for the field arithmetic. (*Some results proved*) |
| [chacha20-rattle](https://github.com/jiayaoqijia/chacha20-rattle) | ChaCha20 and XChaCha20 stream ciphers. (*Core behavior proved*) |
| [ed25519-dalek-rattle](https://github.com/jiayaoqijia/ed25519-dalek-rattle) | Ed25519 signing and verification with the Rust crate’s API. (*Core behavior proved*) |
| [getrandom-rattle](https://github.com/jiayaoqijia/getrandom-rattle) | Fills byte buffers with randomness supplied by Linux. (*Core behavior proved*) |
| [k256-rattle](https://github.com/jiayaoqijia/k256-rattle) | Keys, ECDSA signatures, key recovery, and ECDH on secp256k1, the curve of Bitcoin and Ethereum. Not constant-time. (*Core behavior proved*) |
| [md-5-rattle](https://github.com/jiayaoqijia/md-5-rattle) | MD5 digests for compatibility with legacy formats. (*Core behavior proved*) |
| [openssl-rattle](https://github.com/jiayaoqijia/openssl-rattle) | OpenSSL primitives with result proofs for selected hashes, MACs, key derivation functions, and authenticated ciphers. (*Some results proved*) |
| [ripemd-rattle](https://github.com/jiayaoqijia/ripemd-rattle) | RIPEMD-160 digests for Bitcoin addresses and other formats that need them. (*Core behavior proved*) |
| [scrypt-rattle](https://github.com/jiayaoqijia/scrypt-rattle) | Keys from passwords with scrypt and PBKDF2-HMAC-SHA-256. (*Core behavior proved*) |
| [sha1-rattle](https://github.com/jiayaoqijia/sha1-rattle) | SHA-1 digests for compatibility with legacy formats. (*Core behavior proved*) |
| [siphasher-rattle](https://github.com/jiayaoqijia/siphasher-rattle) | SipHash-1-3 and SipHash-2-4 for keyed hashing. (*Core behavior proved*) |
| [tiny-keccak-rattle](https://github.com/jiayaoqijia/tiny-keccak-rattle) | Keccak-256, SHA-3, SHAKE, cSHAKE, KMAC, TupleHash, and ParallelHash. (*Core behavior proved*) |
| [x25519-dalek-rattle](https://github.com/jiayaoqijia/x25519-dalek-rattle) | X25519 key exchange, with a proof that both sides get the same secret. Not known to be constant-time. (*Core behavior proved*) |
| [zeroize-rattle](https://github.com/jiayaoqijia/zeroize-rattle) | In-place clearing of sensitive values, with tests for write retention. (*Some results proved*) |

### Checksums and fast hashes

| Library | Details |
| --- | --- |
| [adler2-rattle](https://github.com/jiayaoqijia/adler2-rattle) | Incremental Adler-32 checksums for zlib data. (*Core behavior proved*) |
| [crc32fast-rattle](https://github.com/jiayaoqijia/crc32fast-rattle) | CRC-32 checksums for formats such as gzip and ZIP. (*Core behavior proved*) |
| [fnv-rattle](https://github.com/jiayaoqijia/fnv-rattle) | FNV-1a hashing and hash-map adapters. (*Core behavior proved*) |
| [foldhash-rattle](https://github.com/jiayaoqijia/foldhash-rattle) | Fast, seeded hashing for hash-map keys. (*Core behavior proved*) |
| [rustc-hash-rattle](https://github.com/jiayaoqijia/rustc-hash-rattle) | Fx hashing, as used by the Rust compiler. (*Core behavior proved*) |

### Collections

| Library | Details |
| --- | --- |
| [arrayvec-rattle](https://github.com/jiayaoqijia/arrayvec-rattle) | Fixed-capacity vectors and strings backed by arrays. (*Core behavior proved*) |
| [bytes-rattle](https://github.com/jiayaoqijia/bytes-rattle) | Shared byte buffers and cursor-style reads and writes. (*Core behavior proved*) |
| [either-rattle](https://github.com/jiayaoqijia/either-rattle) | An enum for values that can take one of two types. (*Core behavior proved*) |
| [fixedbitset-rattle](https://github.com/jiayaoqijia/fixedbitset-rattle) | Compact sets of integer indices stored as bits. (*Core behavior proved*) |
| [indexmap-rattle](https://github.com/jiayaoqijia/indexmap-rattle) | Hash maps and sets that preserve insertion order. (*Core behavior proved*) |
| [lru-rattle](https://github.com/jiayaoqijia/lru-rattle) | A bounded cache that evicts the least recently used item. (*Core behavior proved*) |
| [once_cell-rattle](https://github.com/jiayaoqijia/once_cell-rattle) | Write-once cells and values initialized on first use. (*Specific guarantees*) |
| [slab-rattle](https://github.com/jiayaoqijia/slab-rattle) | Slot-based storage with stable keys for live entries. (*Core behavior proved*) |
| [smallvec-rattle](https://github.com/jiayaoqijia/smallvec-rattle) | Vectors that store short sequences inline and spill to the heap as they grow. (*Core behavior proved*) |
| [tinyvec-rattle](https://github.com/jiayaoqijia/tinyvec-rattle) | Vectors in an array or a borrowed slice, or on the heap once they grow, where unused slots hold default values. (*Core behavior proved*) |

### Text and search

| Library | Details |
| --- | --- |
| [aho-corasick-rattle](https://github.com/jiayaoqijia/aho-corasick-rattle) | Search for multiple patterns in a single pass. (*Core behavior proved*) |
| [heck-rattle](https://github.com/jiayaoqijia/heck-rattle) | Unicode-aware conversion between naming styles such as snake_case and CamelCase. (*Core behavior proved*) |
| [idna-rattle](https://github.com/jiayaoqijia/idna-rattle) | Punycode conversion and DNS length checks. (*Some results proved*) |
| [memchr-rattle](https://github.com/jiayaoqijia/memchr-rattle) | SIMD-accelerated search for bytes and substrings. (*Core behavior proved*) |
| [strsim-rattle](https://github.com/jiayaoqijia/strsim-rattle) | Levenshtein and Damerau–Levenshtein edit distances. (*Core behavior proved*) |
| [unicode-ident-rattle](https://github.com/jiayaoqijia/unicode-ident-rattle) | Unicode rules for characters that begin or continue identifiers. (*Core behavior proved*) |
| [unicode-normalization-rattle](https://github.com/jiayaoqijia/unicode-normalization-rattle) | Canonical and compatibility normalization for Unicode strings. (*Core behavior proved*) |
| [utf8parse-rattle](https://github.com/jiayaoqijia/utf8parse-rattle) | Incremental UTF-8 decoding one byte at a time. (*Core behavior proved*) |

### Numbers and formats

| Library | Details |
| --- | --- |
| [base64-rattle](https://github.com/jiayaoqijia/base64-rattle) | SIMD Base64 encoding and decoding. (*Core behavior proved*) |
| [bs58-rattle](https://github.com/jiayaoqijia/bs58-rattle) | Base58 text for Bitcoin addresses, Solana keys, and similar formats, with checksums. (*Core behavior proved*) |
| [byteorder-rattle](https://github.com/jiayaoqijia/byteorder-rattle) | Read and write integers in big-endian or little-endian byte order. (*Core behavior proved*) |
| [form_urlencoded-rattle](https://github.com/jiayaoqijia/form_urlencoded-rattle) | Parse and serialize URL-encoded form fields. (*Core behavior proved*) |
| [hex-rattle](https://github.com/jiayaoqijia/hex-rattle) | Hexadecimal encoding and decoding with SIMD support. (*Core behavior proved*) |
| [httpdate-rattle](https://github.com/jiayaoqijia/httpdate-rattle) | Parse and format timestamps used in HTTP headers. (*Core behavior proved*) |
| [itoa-rattle](https://github.com/jiayaoqijia/itoa-rattle) | Format integers as decimal text. (*Core behavior proved*) |
| [leb128-rattle](https://github.com/jiayaoqijia/leb128-rattle) | Encode and decode variable-length integers in LEB128. (*Core behavior proved*) |
| [num-bigint-rattle](https://github.com/jiayaoqijia/num-bigint-rattle) | Arbitrary-precision integer arithmetic. (*Core behavior proved*) |
| [num-traits-rattle](https://github.com/jiayaoqijia/num-traits-rattle) | Numeric traits for primitive and wrapping integers. (*Some results proved*) |
| [percent-encoding-rattle](https://github.com/jiayaoqijia/percent-encoding-rattle) | Percent-escape and unescape URL bytes. (*Core behavior proved*) |
| [rand_core-rattle](https://github.com/jiayaoqijia/rand_core-rattle) | Random-generator traits, seed expansion, and block buffering. (*Core behavior proved*) |
| [rattle-protobuf](https://github.com/IbraheemNofal/rattle-protobuf) | Protocol Buffers wire decoder with a result proof for variable-length integers and reference tests for message traversal. (*Some results proved*) |
| [semver-rattle](https://github.com/jiayaoqijia/semver-rattle) | Semantic versions and Cargo-style version constraints. (*Core behavior proved*) |
| [snap-rattle](https://github.com/jiayaoqijia/snap-rattle) | Snappy compression, for single blocks and framed streams. (*Core behavior proved*) |
| [uuid-rattle](https://github.com/jiayaoqijia/uuid-rattle) | UUID handling based on RFC 9562. (*Core behavior proved*) |
| [zmij-rattle](https://github.com/jiayaoqijia/zmij-rattle) | Format floating-point numbers as the shortest decimal strings that round-trip. (*Core behavior proved*) |

## Contributing

Use the [inclusion request form](https://github.com/alt-research/awesome-rattle/issues/new?template=01-request-inclusion.yml) to suggest a project. See the [contribution guide](CONTRIBUTING.md) for source review, pull requests, and corrections.

## License

[CC0 1.0 Universal](LICENSE) applies to the original material in this repository. Linked projects and cited sources are governed by their own terms.
