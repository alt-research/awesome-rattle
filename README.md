<h1 align="center">Awesome Rattle</h1>

<p align="center">A curated guide to Rattle, Anthropic’s Rust-like research language for programs with machine-checked contracts.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge-flat.svg" alt="Awesome"></a>
  <a href="#libraries"><img src="https://img.shields.io/badge/libraries-97-0969da" alt="Libraries: 97"></a>
  <a href="#proof-coverage"><img src="https://img.shields.io/badge/core_behavior_proved-84_of_97-1a7f37" alt="Core behavior proved in 84 of 97 libraries"></a>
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

**Community project.** Awesome Rattle reviews listings on a best-effort basis and makes no guarantees about their safety or whether they work.

Read the guide’s [`max` contract](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md#contracts) to see how a function promises to return the larger number. For a first build, set up the compiler on x86-64 Linux and follow the [expression compiler demo](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md). Try changing the input expression and compare the executable’s output with what the expression means.

- [Rattle](https://github.com/anthropics/rattle) — Official repository for the compiler, standard library, AnTT proof assistant, and x86 model. Anthropic describes the project as a research preview.
- [Compiler setup](https://github.com/anthropics/rattle/blob/main/rattle/README.md) — Build the toolchain and run your first program.
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md) — Learn to write contracts, express invariants, and prove a function’s behavior.
- [Language reference](https://github.com/anthropics/rattle/blob/main/rattle/docs/REFERENCE.md) — Look up syntax and contract rules while writing Rattle.
- [AnTT primer](https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md) — Learn the proof language used in Rattle contracts.
- [Rattlify](https://github.com/HiradEmami/rattlify) — Interactive lessons and puzzles for learning to read and write contracts in a browser.

## Tools

- [rattle-arm](https://github.com/jiayaoqijia/rattle-arm) — Port of Rattle to Apple silicon Macs and Linux on ARM. Its proofs stop at MIR, the compiler’s intermediate code, and don’t cover the ARM executable.
- [Rattle Index](https://github.com/safdafang/rattle-index) — Unofficial searchable index of Rattle and AnTT repositories, with a JSON export and a static scan of their source for contracts, axioms, and unproved targets. The scan does not run the prover.
- [rattle-lsp](https://github.com/Maokami/rattle-lsp) — Neovim integration for jumping from Rattle contracts to AnTT definitions and inspecting proof goals.
- [rattle-pkg](https://github.com/alt-research/awesome-rattle/tree/master/tools) — Search this catalog, pin libraries for Bazel, install skills and preview dependencies through a read-only MCP server.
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

- 🟢 **Core behavior proved**\
  **84 libraries (87%)** — The proofs show that each core function returns the result its specification defines.
- 🟠 **Some results proved**\
  **8 libraries (8%)** — The proofs show that some core functions return the results their specifications define.
- 🟠 **Specific guarantees**\
  **3 libraries (3%)** — Proofs cover particular rules, such as avoiding data races.
- 🔴 **Memory safety**\
  **2 libraries (2%)** — Proofs cover safe memory access, such as staying within array bounds.

Most labels were first compiled for [PQ Tracker (pqtracker.xyz)](https://pqtracker.xyz/), whose Rattle page has moved here. That review, as of 21 Dec 2026, compared the labels with the repositories without rebuilding the proofs. The labels for these libraries come from their own proof notes: [alloy-rlp-rattle](https://github.com/jiayaoqijia/alloy-rlp-rattle/blob/main/SOUNDNESS.md), [argon2-rattle](https://github.com/jiayaoqijia/argon2-rattle/blob/main/SOUNDNESS.md), [bit-vec-rattle](https://github.com/jiayaoqijia/bit-vec-rattle/blob/main/SOUNDNESS.md), [blake2-rattle](https://github.com/jiayaoqijia/blake2-rattle/blob/main/SOUNDNESS.md), [bls12_381-rattle](https://github.com/jiayaoqijia/bls12_381-rattle/blob/main/SOUNDNESS.md), [bs58-rattle](https://github.com/jiayaoqijia/bs58-rattle/blob/main/SOUNDNESS.md), [c-kzg-rattle](https://github.com/jiayaoqijia/c-kzg-rattle/blob/main/SOUNDNESS.md), [ciborium-rattle](https://github.com/jiayaoqijia/ciborium-rattle/blob/main/SOUNDNESS.md), [crc-rattle](https://github.com/jiayaoqijia/crc-rattle/blob/main/SOUNDNESS.md), [csv-core-rattle](https://github.com/jiayaoqijia/csv-core-rattle/blob/main/SOUNDNESS.md), [ethereum_ssz-rattle](https://github.com/jiayaoqijia/ethereum_ssz-rattle/blob/main/SOUNDNESS.md), [fdt-rattle](https://github.com/jiayaoqijia/fdt-rattle/blob/main/SOUNDNESS.md), [hdrhistogram-rattle](https://github.com/jiayaoqijia/hdrhistogram-rattle/blob/main/SOUNDNESS.md), [hkdf-rattle](https://github.com/jiayaoqijia/hkdf-rattle/blob/main/SOUNDNESS.md), [hpack-rattle](https://github.com/jiayaoqijia/hpack-rattle/blob/main/SOUNDNESS.md), [ipnet-rattle](https://github.com/jiayaoqijia/ipnet-rattle/blob/main/SOUNDNESS.md), [k256-rattle](https://github.com/jiayaoqijia/k256-rattle/blob/main/SOUNDNESS.md), [lz4_flex-rattle](https://github.com/jiayaoqijia/lz4_flex-rattle/blob/main/SOUNDNESS.md), [modexp-rattle](https://github.com/jiayaoqijia/modexp-rattle/blob/main/SOUNDNESS.md), [murmur3-rattle](https://github.com/jiayaoqijia/murmur3-rattle/blob/main/SOUNDNESS.md), [p256-rattle](https://github.com/jiayaoqijia/p256-rattle/blob/main/SOUNDNESS.md), [pem-rattle](https://github.com/jiayaoqijia/pem-rattle/blob/main/SOUNDNESS.md), [postcard-rattle](https://github.com/jiayaoqijia/postcard-rattle/blob/main/SOUNDNESS.md), [qoi-rattle](https://github.com/jiayaoqijia/qoi-rattle/blob/main/SOUNDNESS.md), [qpack-rattle](https://github.com/jiayaoqijia/qpack-rattle/blob/main/SOUNDNESS.md), [rattle-dataframe](https://github.com/alexvresearch/rattle-dataframe/blob/0c4464451159891b915a4f94b88124d661083e85/docs/verification.md#where-the-guarantees-apply), [rattle-machine-learning](https://github.com/alexvresearch/rattle-machine-learning/blob/23e15aea1b002d61ca2e4dae693205ed1b8e13db/CONTRIBUTING.md#proof-coverage), [rattle-parallel](https://github.com/alexvresearch/rattle-parallel/blob/1f0f36ff6a7c851273d90dc133fca589513c9065/CONTRIBUTING.md#proof-coverage), [rattle-protobuf](https://github.com/IbraheemNofal/rattle-protobuf#proofs-vs-unit-tests), [rbtree-rattle](https://github.com/jiayaoqijia/rbtree-rattle/blob/main/SOUNDNESS.md), [reed-solomon-erasure-rattle](https://github.com/jiayaoqijia/reed-solomon-erasure-rattle/blob/main/SOUNDNESS.md), [ripemd-rattle](https://github.com/jiayaoqijia/ripemd-rattle/blob/main/SOUNDNESS.md), [rmp-rattle](https://github.com/jiayaoqijia/rmp-rattle/blob/main/SOUNDNESS.md), [roaring-rattle](https://github.com/jiayaoqijia/roaring-rattle/blob/main/SOUNDNESS.md), [ruint-rattle](https://github.com/jiayaoqijia/ruint-rattle/blob/main/SOUNDNESS.md), [rustls-webpki-rattle](https://github.com/jiayaoqijia/rustls-webpki-rattle/blob/main/SOUNDNESS.md), [scrypt-rattle](https://github.com/jiayaoqijia/scrypt-rattle/blob/main/SOUNDNESS.md), [serde_json-rattle](https://github.com/jiayaoqijia/serde_json-rattle/blob/main/SOUNDNESS.md), [sfv-rattle](https://github.com/jiayaoqijia/sfv-rattle/blob/main/SOUNDNESS.md), [shlex-rattle](https://github.com/jiayaoqijia/shlex-rattle/blob/main/SOUNDNESS.md), [snap-rattle](https://github.com/jiayaoqijia/snap-rattle/blob/main/SOUNDNESS.md), [substrate-bn-rattle](https://github.com/jiayaoqijia/substrate-bn-rattle/blob/main/SOUNDNESS.md), [tiny-keccak-rattle](https://github.com/jiayaoqijia/tiny-keccak-rattle/blob/main/SOUNDNESS.md), [tinyvec-rattle](https://github.com/jiayaoqijia/tinyvec-rattle/blob/main/SOUNDNESS.md), [toml-rattle](https://github.com/jiayaoqijia/toml-rattle/blob/main/SOUNDNESS.md), [twox-hash-rattle](https://github.com/jiayaoqijia/twox-hash-rattle/blob/main/SOUNDNESS.md), [unicode-bidi-rattle](https://github.com/jiayaoqijia/unicode-bidi-rattle/blob/main/SOUNDNESS.md), [unicode-segmentation-rattle](https://github.com/jiayaoqijia/unicode-segmentation-rattle/blob/main/SOUNDNESS.md), [url-rattle](https://github.com/jiayaoqijia/url-rattle/blob/main/SOUNDNESS.md) and [x25519-dalek-rattle](https://github.com/jiayaoqijia/x25519-dalek-rattle/blob/main/SOUNDNESS.md).

## Libraries

### Post-quantum cryptography

| Library | Proof | Details |
| --- | --- | --- |
| [leanVM-rattle](https://github.com/jiayaoqijia/leanVM-rattle) | 🔴 Memory safety | Port of Ethereum’s leanVM stack for aggregating post-quantum signatures. Agreement with leanVM is tested, not proved. |
| [pqc-rattle](https://github.com/jiayaoqijia/pqc-rattle) | 🔴 Memory safety | Post-quantum key encapsulation and signatures, including ML-KEM, ML-DSA, and SLH-DSA. What the schemes compute is tested, not proved. |

### Cryptography and randomness

bls12_381-rattle, c-kzg-rattle, ed25519-dalek-rattle, k256-rattle, p256-rattle, substrate-bn-rattle, and x25519-dalek-rattle use elliptic curves, which a large enough quantum computer could break.

| Library | Proof | Details |
| --- | --- | --- |
| [argon2-rattle](https://github.com/jiayaoqijia/argon2-rattle) | 🟢 Core behavior proved | Single-threaded Argon2id v19 with configurable lanes, passes, memory and tag length. |
| [blake2-rattle](https://github.com/jiayaoqijia/blake2-rattle) | 🟢 Core behavior proved | BLAKE2b digests and keyed hashing, as RFC 7693 defines them. BLAKE2s is missing. Nothing is proved about timing, and keys stay in memory. |
| [blake3-rattle](https://github.com/jiayaoqijia/blake3-rattle) | 🟢 Core behavior proved | BLAKE3 digests and keyed hashing. |
| [bls12_381-rattle](https://github.com/jiayaoqijia/bls12_381-rattle) | 🟠 Some results proved | BLS12-381 curve, pairing, and signatures for Ethereum, with proofs for the field arithmetic. The curve, pairing, and signatures are tested, not proved. Not constant-time, so never use it with real keys. |
| [c-kzg-rattle](https://github.com/jiayaoqijia/c-kzg-rattle) | 🟠 Some results proved | KZG commitments and proofs for Ethereum blobs and cells, with proofs for the field arithmetic. Commitments and proofs are tested, not proved. |
| [chacha20-rattle](https://github.com/jiayaoqijia/chacha20-rattle) | 🟢 Core behavior proved | ChaCha20 and XChaCha20 stream ciphers. |
| [ed25519-dalek-rattle](https://github.com/jiayaoqijia/ed25519-dalek-rattle) | 🟢 Core behavior proved | Ed25519 signing and verification with the Rust crate’s API. |
| [getrandom-rattle](https://github.com/jiayaoqijia/getrandom-rattle) | 🟢 Core behavior proved | Fills byte buffers with randomness supplied by Linux. That the bytes are random is the kernel’s promise, not something proved here. |
| [hkdf-rattle](https://github.com/jiayaoqijia/hkdf-rattle) | 🟢 Core behavior proved | HKDF with SHA-256 for byte slices, streamed inputs and multipart context. |
| [k256-rattle](https://github.com/jiayaoqijia/k256-rattle) | 🟢 Core behavior proved | Keys, ECDSA signatures, key recovery, and ECDH on secp256k1, the curve of Bitcoin and Ethereum. Not constant-time, so never use it with real keys. |
| [md-5-rattle](https://github.com/jiayaoqijia/md-5-rattle) | 🟢 Core behavior proved | MD5 digests for compatibility with legacy formats. |
| [modexp-rattle](https://github.com/jiayaoqijia/modexp-rattle) | 🟢 Core behavior proved | Powers modulo a number, for numbers of every length, as in RSA and Ethereum’s contract 0x05. Not constant-time, so not for secret exponents. |
| [openssl-rattle](https://github.com/jiayaoqijia/openssl-rattle) | 🟠 Some results proved | OpenSSL primitives with result proofs for selected hashes, MACs, key derivation functions, and authenticated ciphers. The rest, such as SHA-1, CMAC, and PBKDF2, is only tested. |
| [p256-rattle](https://github.com/jiayaoqijia/p256-rattle) | 🟢 Core behavior proved | Verifies ECDSA signatures on P-256, the curve of passkeys and many certificates. It cannot sign. |
| [ripemd-rattle](https://github.com/jiayaoqijia/ripemd-rattle) | 🟢 Core behavior proved | RIPEMD-160 digests for Bitcoin addresses and other formats that need them. RIPEMD-128, RIPEMD-256, and RIPEMD-320 are missing. |
| [rustls-webpki-rattle](https://github.com/jiayaoqijia/rustls-webpki-rattle) | 🟢 Core behavior proved | ASCII DNS name matching on certificate subject alternative names, with exact names and one-label wildcards. |
| [scrypt-rattle](https://github.com/jiayaoqijia/scrypt-rattle) | 🟢 Core behavior proved | Keys from passwords with scrypt and PBKDF2-HMAC-SHA-256. Not constant-time, so never use it with real passwords. |
| [sha1-rattle](https://github.com/jiayaoqijia/sha1-rattle) | 🟢 Core behavior proved | SHA-1 digests for compatibility with legacy formats. |
| [siphasher-rattle](https://github.com/jiayaoqijia/siphasher-rattle) | 🟢 Core behavior proved | SipHash-1-3 and SipHash-2-4 for keyed hashing. |
| [substrate-bn-rattle](https://github.com/jiayaoqijia/substrate-bn-rattle) | 🟢 Core behavior proved | Adds and multiplies points in the first group of BN254, as Ethereum’s contracts 0x06 and 0x07 do. It has no pairing. Not constant-time. |
| [tiny-keccak-rattle](https://github.com/jiayaoqijia/tiny-keccak-rattle) | 🟢 Core behavior proved | Keccak-256, SHA-3, SHAKE, cSHAKE, KMAC, TupleHash, and ParallelHash. Nothing is proved about timing, so never use KMAC with a real key. |
| [x25519-dalek-rattle](https://github.com/jiayaoqijia/x25519-dalek-rattle) | 🟢 Core behavior proved | X25519 key exchange, with a proof that both sides get the same secret. Not known to be constant-time, so never use it with real keys. |
| [zeroize-rattle](https://github.com/jiayaoqijia/zeroize-rattle) | 🟠 Some results proved | In-place clearing of sensitive values, with tests for write retention. |

### Checksums and fast hashes

| Library | Proof | Details |
| --- | --- | --- |
| [adler2-rattle](https://github.com/jiayaoqijia/adler2-rattle) | 🟢 Core behavior proved | Incremental Adler-32 checksums for zlib data. |
| [crc-rattle](https://github.com/jiayaoqijia/crc-rattle) | 🟢 Core behavior proved | All CRCs up to 128 bits, with a catalog of 113 algorithms. They catch accidents, not attackers. |
| [crc32fast-rattle](https://github.com/jiayaoqijia/crc32fast-rattle) | 🟢 Core behavior proved | CRC-32 checksums for formats such as gzip and ZIP. |
| [fnv-rattle](https://github.com/jiayaoqijia/fnv-rattle) | 🟢 Core behavior proved | FNV-1a hashing and hash-map adapters. |
| [foldhash-rattle](https://github.com/jiayaoqijia/foldhash-rattle) | 🟢 Core behavior proved | Fast, seeded hashing for hash-map keys. |
| [murmur3-rattle](https://github.com/jiayaoqijia/murmur3-rattle) | 🟢 Core behavior proved | MurmurHash3 with 32 and 128 bits, for hash tables and Bloom filters. Not a cryptographic hash. |
| [rustc-hash-rattle](https://github.com/jiayaoqijia/rustc-hash-rattle) | 🟢 Core behavior proved | Fx hashing, as used by the Rust compiler. |
| [twox-hash-rattle](https://github.com/jiayaoqijia/twox-hash-rattle) | 🟢 Core behavior proved | XXH32 and XXH64 for byte slices and streams. |

### Collections

| Library | Proof | Details |
| --- | --- | --- |
| [arrayvec-rattle](https://github.com/jiayaoqijia/arrayvec-rattle) | 🟢 Core behavior proved | Fixed-capacity vectors and strings backed by arrays. |
| [bit-vec-rattle](https://github.com/jiayaoqijia/bit-vec-rattle) | 🟢 Core behavior proved | A growable vector of bits, packed into words of 32 bits. |
| [bytes-rattle](https://github.com/jiayaoqijia/bytes-rattle) | 🟢 Core behavior proved | Shared byte buffers and cursor-style reads and writes. |
| [either-rattle](https://github.com/jiayaoqijia/either-rattle) | 🟢 Core behavior proved | An enum for values that can take one of two types. |
| [fixedbitset-rattle](https://github.com/jiayaoqijia/fixedbitset-rattle) | 🟢 Core behavior proved | Compact sets of integer indices stored as bits. |
| [hdrhistogram-rattle](https://github.com/jiayaoqijia/hdrhistogram-rattle) | 🟢 Core behavior proved | Histograms of high dynamic range, which count values such as response times and answer for percentiles. |
| [indexmap-rattle](https://github.com/jiayaoqijia/indexmap-rattle) | 🟢 Core behavior proved | Hash maps and sets that preserve insertion order. |
| [lru-rattle](https://github.com/jiayaoqijia/lru-rattle) | 🟢 Core behavior proved | A bounded cache that evicts the least recently used item. |
| [once_cell-rattle](https://github.com/jiayaoqijia/once_cell-rattle) | 🟠 Specific guarantees | Write-once cells and values initialized on first use. Freedom from data races is proved. That `get` finds what `set` stored is tested, not proved. |
| [rattle-dataframe](https://github.com/alexvresearch/rattle-dataframe) | 🟠 Some results proved | Typed tables and nullable batches with joins, grouping, and Arrow and Parquet I/O. Proofs cover selected transforms and byte reads. |
| [rattle-parallel](https://github.com/alexvresearch/rattle-parallel) | 🟠 Specific guarantees | Rayon-style data-parallel collections and algorithms. Proofs cover partition layout and ordered gathering. |
| [rbtree-rattle](https://github.com/jiayaoqijia/rbtree-rattle) | 🟢 Core behavior proved | Sorted map backed by a red-black tree, with double-ended range iterators. |
| [roaring-rattle](https://github.com/jiayaoqijia/roaring-rattle) | 🟢 Core behavior proved | Compressed sets of 32-bit integers with arrays, bitmaps and single runs. |
| [slab-rattle](https://github.com/jiayaoqijia/slab-rattle) | 🟢 Core behavior proved | Slot-based storage with stable keys for live entries. |
| [smallvec-rattle](https://github.com/jiayaoqijia/smallvec-rattle) | 🟢 Core behavior proved | Vectors that store short sequences inline and spill to the heap as they grow. |
| [tinyvec-rattle](https://github.com/jiayaoqijia/tinyvec-rattle) | 🟢 Core behavior proved | Vectors in an array or a borrowed slice, or on the heap once they grow, where unused slots hold default values. The proofs don’t say when `Extend`, `FromIterator`, and `From` an array panic. |

### Text and search

| Library | Proof | Details |
| --- | --- | --- |
| [aho-corasick-rattle](https://github.com/jiayaoqijia/aho-corasick-rattle) | 🟢 Core behavior proved | Search for multiple patterns in a single pass. |
| [heck-rattle](https://github.com/jiayaoqijia/heck-rattle) | 🟢 Core behavior proved | Unicode-aware conversion between naming styles such as snake_case and CamelCase. |
| [idna-rattle](https://github.com/jiayaoqijia/idna-rattle) | 🟠 Some results proved | Punycode conversion and DNS length checks. The rest of the crate, such as `domain_to_ascii`, is missing. |
| [memchr-rattle](https://github.com/jiayaoqijia/memchr-rattle) | 🟢 Core behavior proved | SIMD-accelerated search for bytes and substrings. |
| [shlex-rattle](https://github.com/jiayaoqijia/shlex-rattle) | 🟢 Core behavior proved | Splits a command line into words as a shell does, and quotes words so that a shell reads them back. |
| [strsim-rattle](https://github.com/jiayaoqijia/strsim-rattle) | 🟢 Core behavior proved | Levenshtein and Damerau–Levenshtein edit distances. |
| [unicode-bidi-rattle](https://github.com/jiayaoqijia/unicode-bidi-rattle) | 🟢 Core behavior proved | Unicode 16 bidirectional text layout through line reordering, with a UTF-8 interface. |
| [unicode-ident-rattle](https://github.com/jiayaoqijia/unicode-ident-rattle) | 🟢 Core behavior proved | Unicode rules for characters that begin or continue identifiers. |
| [unicode-normalization-rattle](https://github.com/jiayaoqijia/unicode-normalization-rattle) | 🟢 Core behavior proved | Canonical and compatibility normalization for Unicode strings. |
| [unicode-segmentation-rattle](https://github.com/jiayaoqijia/unicode-segmentation-rattle) | 🟢 Core behavior proved | Cuts text into grapheme clusters, words and sentences by Unicode Standard Annex 29, for Unicode 18. |
| [url-rattle](https://github.com/jiayaoqijia/url-rattle) | 🟢 Core behavior proved | Absolute HTTP and HTTPS URLs in a restricted ASCII grammar with stable serialization. |
| [utf8parse-rattle](https://github.com/jiayaoqijia/utf8parse-rattle) | 🟢 Core behavior proved | Incremental UTF-8 decoding one byte at a time. |

### Numbers and formats

| Library | Proof | Details |
| --- | --- | --- |
| [alloy-rlp-rattle](https://github.com/jiayaoqijia/alloy-rlp-rattle) | 🟢 Core behavior proved | Reads and writes RLP, the encoding of Ethereum’s transactions and blocks, and accepts only the one valid encoding of a value. The derive macros are missing. |
| [base64-rattle](https://github.com/jiayaoqijia/base64-rattle) | 🟢 Core behavior proved | SIMD Base64 encoding and decoding. |
| [bs58-rattle](https://github.com/jiayaoqijia/bs58-rattle) | 🟢 Core behavior proved | Base58 text for Bitcoin addresses, Solana keys, and similar formats, with checksums. Not constant-time, so not for secret keys. |
| [byteorder-rattle](https://github.com/jiayaoqijia/byteorder-rattle) | 🟢 Core behavior proved | Read and write integers in big-endian or little-endian byte order. |
| [ciborium-rattle](https://github.com/jiayaoqijia/ciborium-rattle) | 🟢 Core behavior proved | CBOR header encoding and decoding for all eight major types, including raw floating-point bits. |
| [csv-core-rattle](https://github.com/jiayaoqijia/csv-core-rattle) | 🟢 Core behavior proved | CSV records with a strict byte reader and an always-quoted writer. |
| [ethereum_ssz-rattle](https://github.com/jiayaoqijia/ethereum_ssz-rattle) | 🟢 Core behavior proved | Reads and writes SSZ, the encoding of Ethereum’s consensus layer, with its Merkle roots and proofs. |
| [fdt-rattle](https://github.com/jiayaoqijia/fdt-rattle) | 🟢 Core behavior proved | Reads flattened device trees, which tell a kernel or hypervisor which hardware there is. It runs on x86-64 Linux only. |
| [form_urlencoded-rattle](https://github.com/jiayaoqijia/form_urlencoded-rattle) | 🟢 Core behavior proved | Parse and serialize URL-encoded form fields. |
| [hex-rattle](https://github.com/jiayaoqijia/hex-rattle) | 🟢 Core behavior proved | Hexadecimal encoding and decoding with SIMD support. |
| [hpack-rattle](https://github.com/jiayaoqijia/hpack-rattle) | 🟢 Core behavior proved | Header compression of HTTP/2 (RFC 7541), with the Huffman code in both directions. |
| [httpdate-rattle](https://github.com/jiayaoqijia/httpdate-rattle) | 🟢 Core behavior proved | Parse and format timestamps used in HTTP headers. |
| [ipnet-rattle](https://github.com/jiayaoqijia/ipnet-rattle) | 🟢 Core behavior proved | IPv4 and IPv6 networks such as 10.0.0.0/8: which addresses they have, their hosts and subnets, and merging lists of them. |
| [itoa-rattle](https://github.com/jiayaoqijia/itoa-rattle) | 🟢 Core behavior proved | Format integers as decimal text. |
| [leb128-rattle](https://github.com/jiayaoqijia/leb128-rattle) | 🟢 Core behavior proved | Encode and decode variable-length integers in LEB128. |
| [lz4_flex-rattle](https://github.com/jiayaoqijia/lz4_flex-rattle) | 🟢 Core behavior proved | Raw LZ4 blocks with bounded decoding and overlapping matches. |
| [num-bigint-rattle](https://github.com/jiayaoqijia/num-bigint-rattle) | 🟢 Core behavior proved | Arbitrary-precision integer arithmetic. Not constant-time, so not for secret keys. |
| [num-traits-rattle](https://github.com/jiayaoqijia/num-traits-rattle) | 🟠 Some results proved | Numeric traits for primitive and wrapping integers. Floating-point types are missing. |
| [pem-rattle](https://github.com/jiayaoqijia/pem-rattle) | 🟢 Core behavior proved | Canonical PEM encoding and parsing for one headerless block with CRLF line endings. |
| [percent-encoding-rattle](https://github.com/jiayaoqijia/percent-encoding-rattle) | 🟢 Core behavior proved | Percent-escape and unescape URL bytes. |
| [postcard-rattle](https://github.com/jiayaoqijia/postcard-rattle) | 🟢 Core behavior proved | Postcard codecs for signed and unsigned 64-bit integers, byte slices and UTF-8 strings. |
| [qoi-rattle](https://github.com/jiayaoqijia/qoi-rattle) | 🟢 Core behavior proved | QOI image encoding and decoding for packed RGB and RGBA, including runs and color differences. |
| [qpack-rattle](https://github.com/jiayaoqijia/qpack-rattle) | 🟢 Core behavior proved | Stateless QPACK header compression for HTTP/3 with the RFC 9204 static table and Huffman coding. |
| [rand_core-rattle](https://github.com/jiayaoqijia/rand_core-rattle) | 🟢 Core behavior proved | Random-generator traits, seed expansion, and block buffering. It makes no random numbers itself. |
| [rattle-machine-learning](https://github.com/alexvresearch/rattle-machine-learning) | 🟠 Specific guarantees | Classical machine learning with preprocessing, estimators, and cross-validation. Proofs cover fold indexing. |
| [rattle-protobuf](https://github.com/IbraheemNofal/rattle-protobuf) | 🟠 Some results proved | Protocol Buffers wire decoder with a result proof for variable-length integers and reference tests for message traversal. |
| [reed-solomon-erasure-rattle](https://github.com/jiayaoqijia/reed-solomon-erasure-rattle) | 🟢 Core behavior proved | Reed-Solomon erasure coding over GF(256) for two data and two parity shards. |
| [rmp-rattle](https://github.com/jiayaoqijia/rmp-rattle) | 🟢 Core behavior proved | MessagePack length headers for maps, arrays, strings and binary data, with borrowed string and byte payloads. |
| [ruint-rattle](https://github.com/jiayaoqijia/ruint-rattle) | 🟢 Core behavior proved | Unsigned integers of 256 bits, as Ethereum uses them. Not constant-time, so not for secret keys. |
| [semver-rattle](https://github.com/jiayaoqijia/semver-rattle) | 🟢 Core behavior proved | Semantic versions and Cargo-style version constraints. |
| [serde_json-rattle](https://github.com/jiayaoqijia/serde_json-rattle) | 🟢 Core behavior proved | Raw JSON validation with borrowed slices that preserve the spelling of a value. |
| [sfv-rattle](https://github.com/jiayaoqijia/sfv-rattle) | 🟢 Core behavior proved | Reads and writes structured HTTP header values (RFC 9651), as in `Priority` and `Signature-Input`. |
| [snap-rattle](https://github.com/jiayaoqijia/snap-rattle) | 🟢 Core behavior proved | Snappy compression, for single blocks and framed streams. Compressed data is proved to decompress to the input, but its exact bytes are only tested. The stream reader and writer are missing. |
| [toml-rattle](https://github.com/jiayaoqijia/toml-rattle) | 🟢 Core behavior proved | TOML integer token parsing in four bases with signed 64-bit bounds and canonical decimal output. |
| [uuid-rattle](https://github.com/jiayaoqijia/uuid-rattle) | 🟢 Core behavior proved | UUID handling based on RFC 9562. |
| [zmij-rattle](https://github.com/jiayaoqijia/zmij-rattle) | 🟢 Core behavior proved | Format floating-point numbers as the shortest decimal strings that round-trip. |

## Contributing

Use the [inclusion request form](https://github.com/alt-research/awesome-rattle/issues/new?template=01-request-inclusion.yml) to suggest a project. See the [contribution guide](CONTRIBUTING.md) for source review, pull requests, and corrections.

## License

[CC0 1.0 Universal](LICENSE) applies to the original material in this repository. Linked projects and cited sources are governed by their own terms.
