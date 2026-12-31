<h1 align="center">Awesome Rattle</h1>

<p align="center">A curated guide to Rattle, Anthropic’s Rust-like research language for programs with machine-checked contracts.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge-flat.svg" alt="Awesome"></a>
  <a href="#libraries"><img src="https://img.shields.io/badge/libraries-219-0969da" alt="Libraries: 219"></a>
  <a href="#proof-coverage"><img src="https://img.shields.io/badge/core_behavior_proved-159_of_219-1a7f37" alt="Core behavior proved in 159 of 219 libraries"></a>
</p>

<p align="center">
  <a href="https://rattle.to/">Browse the website</a>&emsp;
  <a href="REWRITES.md">Library rewrite tracker</a>&emsp;
  <a href="https://github.com/alt-research/awesome-rattle/issues/new?template=01-request-inclusion.yml">Request project inclusion</a>
</p>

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
- [Rattle Forum](https://rattleforum.com/rattle-first-contract) — Walk through the implementation, specification, and proof of the upstream `max` example, with a companion [Linux setup guide](https://rattleforum.com/install-rattle-linux).
- [Rattle Field Guide](https://rattle-lang.org/) — Independent Rattle tutorial, AnTT syntax and proof-error cheatsheet, and a plain-language guide to what Rattle proofs guarantee.
- [rattle.show](https://rattle.show) — Walkthroughs of Rattle programs that explain what each proof covers and what it assumes, including [zlib](https://rattle.show/exhibit/zlib) and a [worked machine-code example](https://rattle.show/machine-code).
- [Rattlify](https://github.com/HiradEmami/rattlify) — Interactive lessons and puzzles for learning to read and write contracts in a browser.

## Tools

- [Fang](https://github.com/alt-research/awesome-rattle/tree/master/tools) — Package manager for Rattle. Search the catalog, pin libraries for Bazel, install skills, and preview dependencies through a read-only MCP server. Formerly rattle-pkg.
- [Maraca](https://github.com/apenugon/maraca) — Package manager, build system, and registry ([maraca.dev](https://maraca.dev/)) for Rattle with lockfiles, trust policies, contract-strength auditing, and server-side proof checks.
- [rattle-arm](https://github.com/jiayaoqijia/rattle-arm) — Port of Rattle to Apple silicon Macs and Linux on ARM. Its proofs stop at MIR, the compiler’s intermediate code, and don’t cover the ARM executable.
- [rattle-guard](https://github.com/Krshs90/rattle-guard) — Static auditor that flags weak contracts and build settings that skip proofs, with [documented coverage and misses](https://github.com/Krshs90/rattle-guard/blob/f8943e9ad462cd24ae6eacb48c490aa600b51292/docs/accuracy.md).
- [Rattle Index](https://github.com/safdafang/rattle-index) — Searchable Rattle and AnTT catalog with JSON exports, static analysis, and automated Linux build and proof checks for supported projects.
- [rattle-lsp](https://github.com/Maokami/rattle-lsp) — Neovim integration for jumping from Rattle contracts to AnTT definitions and inspecting proof goals.
- [Rattle Toolchain](https://github.com/ngomes82/rattle-toolchain) — Docker build recipe for Rattle and AnTT on Linux amd64.
- [rattle-wasm](https://github.com/RattleNative/rattle-wasm) — Experimental WebAssembly backend for selected Rattle functions, with an SDK and Cloudflare Workers examples.
- [Rewrite Everything](https://rewriteeverything.org/) — Open coordination board tracking verified Rattle rewrites of common libraries and subsystems with per-target verification layer contracts and claim leases.
- [rtly](https://github.com/rattlery/rtly) — Installs and publishes Rattle packages and checks them against the Rattlery registry’s signed log.
- [Sidewinder](https://github.com/MacHatter1/rattle-debug) — Local viewer for failed proof goals, compiler diagnostics, and the assumptions in scope.

## Examples and applications

- [Expression compiler](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md) — A small official example that proves compilation to x86 preserves the meaning of source expressions.
- [Zlib compression](https://github.com/anthropics/rattle/blob/main/rattle/examples/zlib/README.md) — An official example of proving compression and decompression against a format specification.
- [discv5-rattle](https://github.com/jiayaoqijia/discv5-rattle) — Ethereum node discovery with proofs that the executable avoids panics and undefined behavior. Protocol compatibility is tested against specification vectors and other clients.
- [eth-cl-rattle](https://github.com/alt-research/eth-cl-rattle) — Ethereum consensus rules, proved free of panics and undefined behavior. Agreement with Ethereum’s specification is tested, not proved.
- [eth-rattle](https://github.com/alt-research/eth-rattle) — Ethereum execution prototype with proofs scoped to absence of undefined behavior.
- [evm-rattle](https://github.com/alt-research/evm-rattle) — Ethereum Virtual Machine whose opcodes are proved to follow a written specification. Its pairing and BLS12-381 contracts are tested, not proved.
- [Keratine](https://github.com/benelog/keratine) — Web framework written in Rattle, with routing, templates, and database adapters.
- [LemmaDB](https://github.com/reachjalil/lemmadb) — Research database with a PostgreSQL-compatible protocol, checked Rattle engine contracts, and tests for SQL, storage, and networking.
- [llm.rattle](https://github.com/bruce3401/llm.rattle) — Small Llama inference engine with memory-safety proofs and a proved INT8 dot-product routine.
- [ManyTop](https://github.com/intergrado/manytop) — Multi-host system monitor over SSH with an offline demo and [proofs for process accounting and other components](https://github.com/intergrado/manytop/blob/fbc9b3038760cd9c8d0a2169305b849518f08201/proofs/README.md).
- [markitdown-rattle](https://github.com/apenugon/markitdown-rattle) — Document-to-Markdown CLI and stdio MCP server with [proved ZIP and XML guards](https://github.com/apenugon/markitdown-rattle/blob/v0.2.1/PROOFS.md) and tests for conversion and MCP behavior.
- [merm](https://github.com/apenugon/merm) — CLI and stdio MCP server for rendering supported Mermaid diagrams to SVG, with [AnTT proofs for XML escaping and layout helpers](https://github.com/apenugon/merm/blob/c5ee720a0498d7434cd9b59f75fd77216f4ebe54/PROOFS.md).
- [pbr-rattle](https://github.com/apenugon/pbr-rattle) — Procedural PBR texture synthesizer CLI and stdio MCP server with [AnTT proofs for torus wrapping, blending, and dimension guards](https://github.com/apenugon/pbr-rattle/blob/v0.2.1/PROOFS.md).
- [Proven voting API](https://github.com/proven-api/Proven/tree/1c74558a052886be7b3cc8683cb8f9077a36daf6/interop/voting) — In-memory voting example with proved state changes and unchanged state on refusal for the typed handlers, with HTTP and JSON covered by tests.
- [rattle-llm-eval](https://github.com/EricFinland/rattle-llm-eval) — Compares test results and proof-checker acceptance for model-written solutions to 20 Rattle coding tasks.
- [rattle-python](https://github.com/kadaliao/rattle-python) — Python interpreter and typed-subset compiler with memory-safety proofs.
- [Rattle Solana Client](https://github.com/RattleSolana/Rattle-Solana-Client) — Early Solana client prototype with cluster discovery and a published verification roadmap.
- [RattleSQL](https://github.com/RattleSQL/RattleSQL) — Database prototype that reads SQLite snapshots and runs a subset of `SELECT` queries.
- [Sculta](https://github.com/ShuaixinHuang/sculta-rattle) — Parametric 3D modeling toolkit with Rattle geometry code and an offline model viewer.
- [Sinapsi SSH benchmark](https://github.com/insalata-fresca/sinapsi-sshgw/tree/ac95a14eff6df8124658d88e15b5bbdd374cd9e0/benchmarks/rattle-stage1) — Compares six Rust and Rattle implementations of an SSH policy filter, including verification costs and limitations of AI-written contracts.

## Proof coverage

The label next to each library summarizes what its proofs cover. For example, a checksum library can prove that it returns the expected checksum for every input, or it can prove that it reads the input safely.

- 🟢 **Core** — Core behavior proved\
  **159 libraries (73%)** — The proofs show that each core function returns the result its specification defines.
- 🟠 **Partial** — Some results proved\
  **57 libraries (26%)** — The proofs show that some core functions return the results their specifications define.
- 🟠 **Specific** — Specific guarantees\
  **1 library (0%)** — Proofs cover particular rules, such as avoiding data races.
- 🔴 **Memory** — Memory safety\
  **2 libraries (1%)** — Proofs cover safe memory access, such as staying within array bounds.

See the [upstream proof notes](PROOF_SOURCES.md) for the evidence behind these labels.

## Libraries

### Post-quantum cryptography

| Library | Proof | Details |
| --- | --- | --- |
| [leanVM-rattle](https://github.com/alt-research/leanVM-rattle) | 🔴&nbsp;Memory | Ethereum’s leanVM for post-quantum signature aggregation. Agreement is tested. <!-- site-details: Port of Ethereum’s leanVM stack for aggregating post-quantum signatures. Agreement with leanVM is tested, not proved. --> |
| [pqc-rattle](https://github.com/jiayaoqijia/pqc-rattle) | 🔴&nbsp;Memory | Post-quantum key encapsulation and signatures. Proofs cover memory safety. <!-- site-details: Post-quantum key encapsulation and signatures, including ML-KEM, ML-DSA, and SLH-DSA. What the schemes compute is tested, not proved. --> |

### Cryptography and randomness

bls12_381-rattle, c-kzg-rattle, ed25519-dalek-rattle, k256-rattle, p256-rattle, substrate-bn-rattle, and x25519-dalek-rattle use elliptic curves, which a large enough quantum computer could break.

| Library | Proof | Details |
| --- | --- | --- |
| [aes-gcm-rattle](https://github.com/jiayaoqijia/aes-gcm-rattle) | 🟢&nbsp;Core | AES-128-GCM and AES-256-GCM. Sealing, opening and the refusal of altered messages proved. Without AES instructions, and no claim about timing. |
| [aes-gcm-siv-rattle](https://github.com/jiayaoqijia/aes-gcm-siv-rattle) | 🟢&nbsp;Core | AES-128 and AES-256-GCM-SIV of RFC 8452, which survives a repeated nonce. Sealing, opening and refusing are proved. |
| [aes-rattle](https://github.com/jiayaoqijia/aes-rattle) | 🟢&nbsp;Core | AES of FIPS 197 for all three key lengths, with counter mode and CBC with PKCS #7 padding: every block, both modes and their round trips proved. No AES-NI, and neither mode detects tampering. |
| [argon2-rattle](https://github.com/jiayaoqijia/argon2-rattle) | 🟢&nbsp;Core | Single-threaded Argon2id v19 with configurable lanes, passes, memory and tag length. |
| [bcrypt-rattle](https://github.com/jiayaoqijia/bcrypt-rattle) | 🟢&nbsp;Core | The bcrypt password hash, its text format and the check of a password proved. Random salts tested. Its timing depends on the password. |
| [bip32-rattle](https://github.com/jiayaoqijia/bip32-rattle) | 🟢&nbsp;Core | Hierarchical keys of BIP 32 on secp256k1, with paths and xprv and xpub texts. Each key is proved. Not constant time. |
| [bip39-rattle](https://github.com/jiayaoqijia/bip39-rattle) | 🟢&nbsp;Core | BIP-39 word phrases, English. Words, checksum, NFKD and seed are proved, and that the phrase gives the entropy back. |
| [blake2-rattle](https://github.com/jiayaoqijia/blake2-rattle) | 🟢&nbsp;Core | BLAKE2b digests and keyed hashing. Timing is unverified. Keys stay in memory. <!-- site-details: BLAKE2b digests and keyed hashing, as RFC 7693 defines them. BLAKE2s is missing. Nothing is proved about timing, and keys stay in memory. --> |
| [blake3-rattle](https://github.com/jiayaoqijia/blake3-rattle) | 🟢&nbsp;Core | BLAKE3 digests and keyed hashing. |
| [bls12_381-rattle](https://github.com/jiayaoqijia/bls12_381-rattle) | 🟠&nbsp;Partial | BLS12-381 operations. Field proofs only. Variable-time. Use test keys. <!-- site-details: BLS12-381 curve, pairing, and signatures for Ethereum, with proofs for the field arithmetic. The curve, pairing, and signatures are tested, not proved. Not constant-time, so never use it with real keys. --> |
| [c-kzg-rattle](https://github.com/jiayaoqijia/c-kzg-rattle) | 🟠&nbsp;Partial | Ethereum KZG commitments. Proofs cover field arithmetic. <!-- site-details: KZG commitments and proofs for Ethereum blobs and cells, with proofs for the field arithmetic. Commitments and proofs are tested, not proved. --> |
| [chacha20-rattle](https://github.com/jiayaoqijia/chacha20-rattle) | 🟢&nbsp;Core | ChaCha20 and XChaCha20 stream ciphers. |
| [chacha20poly1305-rattle](https://github.com/jiayaoqijia/chacha20poly1305-rattle) | 🟢&nbsp;Core | ChaCha20-Poly1305 of RFC 8439 and XChaCha20-Poly1305. Sealing, opening and the refusal of altered messages proved. No claim about timing. |
| [crypto-bigint-rattle](https://github.com/jiayaoqijia/crypto-bigint-rattle) | 🟢&nbsp;Core | Fixed-size big integers with modular arithmetic and Montgomery form, proved exact and written without secret branches. |
| [ed25519-dalek-rattle](https://github.com/jiayaoqijia/ed25519-dalek-rattle) | 🟢&nbsp;Core | Ed25519 signing and verification with the Rust crate’s API. |
| [fastrand-rattle](https://github.com/jiayaoqijia/fastrand-rattle) | 🟢&nbsp;Core | Fast random numbers, ranges, shuffles and choices, proved against definitions over the seed. Predictable, so not for secrets. |
| [frost-ristretto255-rattle](https://github.com/jiayaoqijia/frost-ristretto255-rattle) | 🟠&nbsp;Partial | Threshold signatures by RFC 9591 with a trusted dealer. Proved: enough honest signers always make a valid signature. |
| [getrandom-rattle](https://github.com/jiayaoqijia/getrandom-rattle) | 🟢&nbsp;Core | Fills byte buffers using Linux kernel randomness. <!-- site-details: Fills byte buffers with randomness supplied by Linux. That the bytes are random is the kernel’s promise, not something proved here. --> |
| [hkdf-rattle](https://github.com/jiayaoqijia/hkdf-rattle) | 🟢&nbsp;Core | HKDF with SHA-256 for byte slices, streamed inputs and multipart context. |
| [hmac-rattle](https://github.com/jiayaoqijia/hmac-rattle) | 🟢&nbsp;Core | HMAC and PBKDF2 with the six SHA-2 hashes, proved against RFC 2104 and RFC 8018. The check accepts only the right tag. |
| [hpke-rattle](https://github.com/jiayaoqijia/hpke-rattle) | 🟢&nbsp;Core | Public-key encryption by RFC 9180 with X25519, HKDF-SHA256, AES-GCM and ChaCha20-Poly1305. The receiver is proved to open what was sealed. |
| [k256-rattle](https://github.com/jiayaoqijia/k256-rattle) | 🟢&nbsp;Core | secp256k1 ECDSA and ECDH. Variable-time. Use test keys. <!-- site-details: Keys, ECDSA signatures, key recovery, and ECDH on secp256k1, the curve of Bitcoin and Ethereum. Not constant-time, so never use it with real keys. --> |
| [light-poseidon-rattle](https://github.com/jiayaoqijia/light-poseidon-rattle) | 🟢&nbsp;Core | Poseidon over BN254 with the Circom parameters, for 1 to 12 inputs. Proved equal to a definition from the paper. |
| [md-5-rattle](https://github.com/jiayaoqijia/md-5-rattle) | 🟢&nbsp;Core | MD5 digests for compatibility with legacy formats. |
| [modexp-rattle](https://github.com/jiayaoqijia/modexp-rattle) | 🟢&nbsp;Core | Arbitrary-size modular exponentiation. Variable-time. Use public exponents. <!-- site-details: Powers modulo a number, for numbers of every length, as in RSA and Ethereum’s contract 0x05. Not constant-time, so not for secret exponents. --> |
| [openssl-rattle](https://github.com/jiayaoqijia/openssl-rattle) | 🟠&nbsp;Partial | OpenSSL primitives with result proofs for selected operations. <!-- site-details: OpenSSL primitives with result proofs for selected hashes, MACs, key derivation functions, and authenticated ciphers. The rest, such as SHA-1, CMAC, and PBKDF2, is only tested. --> |
| [p256-rattle](https://github.com/jiayaoqijia/p256-rattle) | 🟢&nbsp;Core | Verifies ECDSA signatures on P-256, the curve of passkeys and many certificates. It cannot sign. |
| [p384-rattle](https://github.com/jiayaoqijia/p384-rattle) | 🟠&nbsp;Partial | Verifies ECDSA signatures on P-384, with strict DER. Accepts exactly what the standard allows, by its rules for adding points. No signing. |
| [polyval-rattle](https://github.com/jiayaoqijia/polyval-rattle) | 🟢&nbsp;Core | POLYVAL proved to be the one of RFC 8452, and GHASH on top of it, for AES-GCM-SIV and AES-GCM. No carry-less multiplication instructions. |
| [rand_chacha-rattle](https://github.com/jiayaoqijia/rand_chacha-rattle) | 🟢&nbsp;Core | The ChaCha8, ChaCha12 and ChaCha20 generators, with seeking, streams and the traits of rand_core. Every number is proved. |
| [rand_pcg-rattle](https://github.com/jiayaoqijia/rand_pcg-rattle) | 🟢&nbsp;Core | The generators Pcg32, Pcg64, Pcg64Mcg and Pcg64Dxsm, with seeding, output and jumps ahead. Predictable, so not for secrets. |
| [ripemd-rattle](https://github.com/jiayaoqijia/ripemd-rattle) | 🟢&nbsp;Core | RIPEMD-160 digests for Bitcoin addresses and similar formats. <!-- site-details: RIPEMD-160 digests for Bitcoin addresses and other formats that need them. RIPEMD-128, RIPEMD-256, and RIPEMD-320 are missing. --> |
| [rsa-rattle](https://github.com/jiayaoqijia/rsa-rattle) | 🟢&nbsp;Core | RSA signatures with PKCS#1 v1.5 and PSS. Checking accepts exactly what RFC 8017 accepts. No encryption or key generation. |
| [rustls-webpki-rattle](https://github.com/jiayaoqijia/rustls-webpki-rattle) | 🟢&nbsp;Core | ASCII DNS name matching for certificate subject alternative names. <!-- site-details: ASCII DNS name matching on certificate subject alternative names, with exact names and one-label wildcards. --> |
| [schnorrkel-rattle](https://github.com/jiayaoqijia/schnorrkel-rattle) | 🟢&nbsp;Core | Schnorr signatures of Polkadot (sr25519) with Merlin transcripts. Every signature that it makes is proved to verify. |
| [scrypt-rattle](https://github.com/jiayaoqijia/scrypt-rattle) | 🟢&nbsp;Core | scrypt and PBKDF2-HMAC-SHA-256. Variable-time. Use test passwords. <!-- site-details: Keys from passwords with scrypt and PBKDF2-HMAC-SHA-256. Not constant-time, so never use it with real passwords. --> |
| [sha1-rattle](https://github.com/jiayaoqijia/sha1-rattle) | 🟢&nbsp;Core | SHA-1 digests for compatibility with legacy formats. |
| [sha2-rattle](https://github.com/jiayaoqijia/sha2-rattle) | 🟢&nbsp;Core | SHA-224, SHA-256, SHA-384, SHA-512 and SHA-512/224 and /256, proved equal to FIPS 180-4 for messages in any pieces. No SHA instructions. |
| [siphasher-rattle](https://github.com/jiayaoqijia/siphasher-rattle) | 🟢&nbsp;Core | SipHash-1-3 and SipHash-2-4 for keyed hashing. |
| [sm3-rattle](https://github.com/jiayaoqijia/sm3-rattle) | 🟢&nbsp;Core | SM3 digests of GB/T 32905-2016, for whole messages and streams. |
| [sm4-rattle](https://github.com/jiayaoqijia/sm4-rattle) | 🟢&nbsp;Core | SM4 block encryption and decryption of GB/T 32907-2016. Table based, so its timing depends on the key. No modes of operation. |
| [substrate-bn-rattle](https://github.com/jiayaoqijia/substrate-bn-rattle) | 🟢&nbsp;Core | BN254 G1 arithmetic for Ethereum. Variable-time. <!-- site-details: Adds and multiplies points in the first group of BN254, as Ethereum’s contracts 0x06 and 0x07 do. It has no pairing. Not constant-time. --> |
| [subtle-rattle](https://github.com/jiayaoqijia/subtle-rattle) | 🟢&nbsp;Core | Choice, comparisons, selection and CtOption by masks, as the crate has them. Values are proved, compiled timing is not. |
| [tiny-keccak-rattle](https://github.com/jiayaoqijia/tiny-keccak-rattle) | 🟢&nbsp;Core | Keccak, SHA-3, and SHAKE-family hashes. Use test keys for KMAC. <!-- site-details: Keccak-256, SHA-3, SHAKE, cSHAKE, KMAC, TupleHash, and ParallelHash. Nothing is proved about timing, so never use KMAC with a real key. --> |
| [vsss-rs-rattle](https://github.com/jiayaoqijia/vsss-rs-rattle) | 🟢&nbsp;Core | Shamir secret sharing: enough shares are proved to give the secret, and too few to give nothing. Feldman checks on secp256k1. |
| [x25519-dalek-rattle](https://github.com/jiayaoqijia/x25519-dalek-rattle) | 🟢&nbsp;Core | X25519 agreement proof. Timing is unverified. Use test keys. <!-- site-details: X25519 key exchange, with a proof that both sides get the same secret. Not known to be constant-time, so never use it with real keys. --> |
| [x448-rattle](https://github.com/jiayaoqijia/x448-rattle) | 🟢&nbsp;Core | X448 key agreement, proved to be the function of RFC 7748 for every input, with all-zero secrets refused. |
| [zeroize-rattle](https://github.com/jiayaoqijia/zeroize-rattle) | 🟠&nbsp;Partial | In-place clearing of sensitive values, with tests for write retention. |

### Checksums and fast hashes

| Library | Proof | Details |
| --- | --- | --- |
| [adler2-rattle](https://github.com/jiayaoqijia/adler2-rattle) | 🟢&nbsp;Core | Incremental Adler-32 checksums for zlib data. |
| [ahash-rattle](https://github.com/jiayaoqijia/ahash-rattle) | 🟠&nbsp;Partial | The fallback hasher of ahash, which needs no AES instructions, and RandomState with given seeds. No random seeds or maps yet. |
| [crc-rattle](https://github.com/jiayaoqijia/crc-rattle) | 🟢&nbsp;Core | All CRCs up to 128 bits, with a catalog of 113 algorithms. They catch accidents, not attackers. |
| [crc32fast-rattle](https://github.com/jiayaoqijia/crc32fast-rattle) | 🟢&nbsp;Core | CRC-32 checksums for formats such as gzip and ZIP. |
| [fnv-rattle](https://github.com/jiayaoqijia/fnv-rattle) | 🟢&nbsp;Core | FNV-1a hashing and hash-map adapters. |
| [foldhash-rattle](https://github.com/jiayaoqijia/foldhash-rattle) | 🟢&nbsp;Core | Fast, seeded hashing for hash-map keys. |
| [highway-rattle](https://github.com/jiayaoqijia/highway-rattle) | 🟢&nbsp;Core | HighwayHash, keyed, with 64, 128 or 256 bits, in pieces or at once. Its vector code is proved equal to the definition. |
| [murmur3-rattle](https://github.com/jiayaoqijia/murmur3-rattle) | 🟢&nbsp;Core | MurmurHash3 with 32 and 128 bits, for hash tables and Bloom filters. Not a cryptographic hash. |
| [rustc-hash-rattle](https://github.com/jiayaoqijia/rustc-hash-rattle) | 🟢&nbsp;Core | Fx hashing, as used by the Rust compiler. |
| [twox-hash-rattle](https://github.com/jiayaoqijia/twox-hash-rattle) | 🟢&nbsp;Core | XXH32 and XXH64 for byte slices and streams. |
| [wyhash-rattle](https://github.com/jiayaoqijia/wyhash-rattle) | 🟢&nbsp;Core | The fast hash wyhash version 1, its hasher for hash maps and its random numbers. No defence against chosen keys. |
| [xxhash-rust-rattle](https://github.com/jiayaoqijia/xxhash-rust-rattle) | 🟢&nbsp;Core | XXH3 with 64 and 128 bits, one-shot and streaming, proved against the xxHash specification. No XXH32 or XXH64. |

### Collections

| Library | Proof | Details |
| --- | --- | --- |
| [arrayvec-rattle](https://github.com/jiayaoqijia/arrayvec-rattle) | 🟢&nbsp;Core | Fixed-capacity vectors and strings backed by arrays. |
| [bit-vec-rattle](https://github.com/jiayaoqijia/bit-vec-rattle) | 🟢&nbsp;Core | A growable vector of bits, packed into words of 32 bits. |
| [bitvec-rattle](https://github.com/jiayaoqijia/bitvec-rattle) | 🟠&nbsp;Partial | Bit vectors, and views of any memory as bits in either order. A write is proved to change those bits and no others. |
| [bytes-rattle](https://github.com/jiayaoqijia/bytes-rattle) | 🟢&nbsp;Core | Shared byte buffers and cursor-style reads and writes. |
| [either-rattle](https://github.com/jiayaoqijia/either-rattle) | 🟢&nbsp;Core | An enum for values that can take one of two types. |
| [fixedbitset-rattle](https://github.com/jiayaoqijia/fixedbitset-rattle) | 🟢&nbsp;Core | Compact sets of integer indices stored as bits. |
| [hashbrown-rattle](https://github.com/jiayaoqijia/hashbrown-rattle) | 🟢&nbsp;Core | Hash map and set with control bytes and groups. Insertion, lookup, removal, entries, growth and iteration proved for every steady hasher. Fixed seed, no SIMD. |
| [hdrhistogram-rattle](https://github.com/jiayaoqijia/hdrhistogram-rattle) | 🟢&nbsp;Core | High-dynamic-range histograms for values such as response times. <!-- site-details: Histograms of high dynamic range, which count values such as response times and answer for percentiles. --> |
| [heapless-rattle](https://github.com/jiayaoqijia/heapless-rattle) | 🟠&nbsp;Partial | Five collections of fixed capacity that need no allocator: Vec, String, Deque, LinearMap and BinaryHeap. No hash maps or queues. |
| [hyperloglogplus-rattle](https://github.com/jiayaoqijia/hyperloglogplus-rattle) | 🟠&nbsp;Partial | Estimates how many distinct items a stream has. What the sketch holds and merges is proved, the estimate only tested. |
| [im-rattle](https://github.com/jiayaoqijia/im-rattle) | 🟠&nbsp;Partial | A hash map whose old versions stay valid and share their memory, proved for every key type. No vector or sorted map yet. |
| [indexmap-rattle](https://github.com/jiayaoqijia/indexmap-rattle) | 🟢&nbsp;Core | Hash maps and sets that preserve insertion order. |
| [itertools-rattle](https://github.com/jiayaoqijia/itertools-rattle) | 🟠&nbsp;Partial | Twenty-three iterator adaptors, such as unique, merge, join and cartesian_product, each proved against a definition on lists. |
| [lru-rattle](https://github.com/jiayaoqijia/lru-rattle) | 🟢&nbsp;Core | A bounded cache that evicts the least recently used item. |
| [once_cell-rattle](https://github.com/jiayaoqijia/once_cell-rattle) | 🟠&nbsp;Specific | Write-once cells and lazy values. Data-race freedom is proved. <!-- site-details: Write-once cells and values initialized on first use. Freedom from data races is proved. That `get` finds what `set` stored is tested, not proved. --> |
| [petgraph-rattle](https://github.com/jiayaoqijia/petgraph-rattle) | 🟠&nbsp;Partial | Directed graphs with breadth-first and depth-first search, topological order and shortest paths, proved. Nothing undirected yet. |
| [phf-rattle](https://github.com/jiayaoqijia/phf-rattle) | 🟢&nbsp;Core | Maps and sets without collisions for keys known in advance, with proved lookups and a checked generator. No phf_map! macro. |
| [priority-queue-rattle](https://github.com/jiayaoqijia/priority-queue-rattle) | 🟢&nbsp;Core | A priority queue whose priorities can change. pop and peek are proved to give a greatest one, for any order and hash function. |
| [radix_trie-rattle](https://github.com/jiayaoqijia/radix_trie-rattle) | 🟠&nbsp;Partial | A map from byte strings with longest-prefix lookups. Proved: insert and remove change that key and leave every other key alone. |
| [raft-rattle](https://github.com/jiayaoqijia/raft-rattle) | 🟠&nbsp;Partial | The Raft core of one node. Proved: one vote per term, commits never go back, and only with a majority. Not about whole clusters. |
| [rattle-dataframe](https://github.com/alexvresearch/rattle-dataframe) | 🟢&nbsp;Core | Typed tables with proved results and errors for joins, grouping, windows, and file codecs. Whole-file interoperability is tested. <!-- site-details: Public contracts cover joins, groups, windows, expressions, scans, and CSV, JSON Lines, Arrow and Parquet results. Whole-file round trips and interoperability are tested. Filesystem and disk behavior are outside the proofs. --> |
| [rattle-parallel](https://github.com/alexvresearch/rattle-parallel) | 🟢&nbsp;Core | Rayon-style collections with proved results for maps, folds, searches, and sorting. <!-- site-details: Rayon-style parallel collections with proved results for maps, filters, reductions, scans, searches, and stable sorting under the stated callback conditions. --> |
| [rattle-query](https://github.com/alexvresearch/rattle-query) | 🟢&nbsp;Core | In-memory SQL results and errors provably match the library’s specification, though equivalence of indexed joins to testing every row pair remains unproved. <!-- site-details: Runs SQL on in-memory tables. Proofs show that results and errors match the library’s specification, which describes indexed joins. Equivalence to checking every pair of rows remains unproved. Tests compare queries with SQLite. --> |
| [rattle-threads](https://github.com/alexvresearch/rattle-threads) | 🟢&nbsp;Core | Scoped jobs and reusable workers with proved result ownership and ordering for parallel loops. Termination remains open. <!-- site-details: Proofs associate each joined result with its own job and preserve input order for parallel loops. The proofs do not guarantee termination or that an unjoined job runs. --> |
| [rbtree-rattle](https://github.com/jiayaoqijia/rbtree-rattle) | 🟢&nbsp;Core | Sorted map backed by a red-black tree, with double-ended range iterators. |
| [redb-rattle](https://github.com/jiayaoqijia/redb-rattle) | 🟠&nbsp;Partial | An embedded key-value store with transactions: a crash at any point of a commit leaves the old state or the new one, proved under a stated model of the disk. Its own file format, and no pages are freed yet. |
| [roaring-rattle](https://github.com/jiayaoqijia/roaring-rattle) | 🟢&nbsp;Core | Compressed u32 sets with ordered iteration, set algebra and page-based range updates. <!-- site-details: Proved membership, cardinality, ordered traversal, min, max and four set operations. Tested against Rust Roaring and BTreeSet. No serialization, rank, select or 64-bit keys. --> |
| [rs_merkle-rattle](https://github.com/jiayaoqijia/rs_merkle-rattle) | 🟢&nbsp;Core | Merkle trees with proofs for one or many leaves, commits and rollbacks, on SHA-256 or Keccak-256. That an accepted proof implies membership is not proved. |
| [rstar-rattle](https://github.com/jiayaoqijia/rstar-rattle) | 🟠&nbsp;Partial | A tree of points in the plane. Proved: no point is nearer than the one it finds, and a box search finds exactly its points. |
| [slab-rattle](https://github.com/jiayaoqijia/slab-rattle) | 🟢&nbsp;Core | Slot-based storage with stable keys for live entries. |
| [slotmap-rattle](https://github.com/jiayaoqijia/slotmap-rattle) | 🟢&nbsp;Core | Slot map with versioned keys: a removed key never finds a value again, and no key is given twice. SlotMap with the default key only. |
| [smallstr-rattle](https://github.com/jiayaoqijia/smallstr-rattle) | 🟢&nbsp;Core | Strings that keep up to N bytes in place and more on the heap. Proved to act like String and to stay valid UTF-8. |
| [smallvec-rattle](https://github.com/jiayaoqijia/smallvec-rattle) | 🟢&nbsp;Core | Vectors that store short sequences inline and spill to the heap as they grow. |
| [tinyvec-rattle](https://github.com/jiayaoqijia/tinyvec-rattle) | 🟢&nbsp;Core | Array-backed vectors with heap spillover. Some panic behavior is outside the proofs. <!-- site-details: Vectors in an array or a borrowed slice, or on the heap once they grow, where unused slots hold default values. The proofs don’t say when `Extend`, `FromIterator`, and `From` an array panic. --> |
| [virtio-queue-rattle](https://github.com/jiayaoqijia/virtio-queue-rattle) | 🟠&nbsp;Partial | The device side of a split virtqueue, proved for any guest memory. On a flat slice, without atomics or packed queues. |

### Text and search

| Library | Proof | Details |
| --- | --- | --- |
| [aho-corasick-rattle](https://github.com/jiayaoqijia/aho-corasick-rattle) | 🟢&nbsp;Core | Search for multiple patterns in a single pass. |
| [bstr-rattle](https://github.com/jiayaoqijia/bstr-rattle) | 🟢&nbsp;Core | Byte strings that may not be UTF-8: decoding, search, splitting, lines, trimming and replacing. Functions, without BString. |
| [cookie-rattle](https://github.com/jiayaoqijia/cookie-rattle) | 🟢&nbsp;Core | Parse and write a single strict HTTP cookie pair, preserving quotes and embedded equals signs. |
| [cssparser-rattle](https://github.com/jiayaoqijia/cssparser-rattle) | 🟠&nbsp;Partial | CSS tokens after `cssparser`: exactly those of CSS Syntax 3, their ranges covering the text without a gap, for every text; strings and identifiers that it writes are proved to be read back as the same value, so none can end early and add CSS of its own; 2 to 9 times the time of Rust. The `Parser` is tested only, without nested blocks |
| [encoding_rs-rattle](https://github.com/jiayaoqijia/encoding_rs-rattle) | 🟠&nbsp;Partial | 33 of the 40 web encodings, UTF-8, UTF-16 and the single-byte ones, with labels, byte order marks and errors. No East Asian ones. |
| [fst-rattle](https://github.com/jiayaoqijia/fst-rattle) | 🟠&nbsp;Partial | Compact ordered maps of byte strings in the format of the crate. Safe on any bytes, keys in order. That lookups return what was inserted is tested. |
| [globset-rattle](https://github.com/jiayaoqijia/globset-rattle) | 🟢&nbsp;Core | Glob patterns and sets of them. Matching, its shortcuts and the index of a set are proved, how a glob is read is tested. |
| [heck-rattle](https://github.com/jiayaoqijia/heck-rattle) | 🟢&nbsp;Core | Unicode-aware conversion between naming styles such as snake_case and CamelCase. |
| [idna-rattle](https://github.com/jiayaoqijia/idna-rattle) | 🟠&nbsp;Partial | Punycode conversion and DNS length checks. <!-- site-details: Punycode conversion and DNS length checks. The rest of the crate, such as `domain_to_ascii`, is missing. --> |
| [matchit-rattle](https://github.com/jiayaoqijia/matchit-rattle) | 🟢&nbsp;Core | URL router after `matchit`: a lookup in its search tree proved to give the value and the parameters of the route that the definition picks, and never to panic; about 2.8 times the time of Rust. In tests with clashing routes, `insert` keeps or refuses 4 % of them differently than the crate |
| [memchr-rattle](https://github.com/jiayaoqijia/memchr-rattle) | 🟢&nbsp;Core | SIMD-accelerated search for bytes and substrings. |
| [mime-rattle](https://github.com/jiayaoqijia/mime-rattle) | 🟢&nbsp;Core | Normalize a parameter-free media type with an optional single suffix to lowercase ASCII. |
| [pathdiff-rattle](https://github.com/jiayaoqijia/pathdiff-rattle) | 🟢&nbsp;Core | The relative path from one Linux path to another, proved for every two paths, with the cases that have no answer. |
| [pulldown-cmark-rattle](https://github.com/jiayaoqijia/pulldown-cmark-rattle) | 🟠&nbsp;Partial | CommonMark to events and HTML. Balanced tags, ranges inside the text and the escaping are proved. Which events a text gives is tested. |
| [regex-automata-rattle](https://github.com/jiayaoqijia/regex-automata-rattle) | 🟠&nbsp;Partial | Regular expressions by a PikeVM. Proved: a match is found exactly when there is one, none starts earlier, and the steps are bounded. The parser is tested. |
| [regex-syntax-rattle](https://github.com/jiayaoqijia/regex-syntax-rattle) | 🟠&nbsp;Partial | Regex patterns to the `Hir` of `regex-syntax`: no pattern panics, and union, intersection, difference and negation of character classes proved to give exactly the right members; at most 1.3 times the time of Rust. That patterns are read as in the crate is tested. No `Ast`, no boolean Unicode properties |
| [shlex-rattle](https://github.com/jiayaoqijia/shlex-rattle) | 🟢&nbsp;Core | Splits a command line into words as a shell does, and quotes words so that a shell reads them back. |
| [similar-rattle](https://github.com/jiayaoqijia/similar-rattle) | 🟠&nbsp;Partial | Diffs of lines, words, characters and lists with Myers’ algorithm. That a diff rebuilds both sides is proved. Where lines and words end, ratios and unified output are tested. |
| [strsim-rattle](https://github.com/jiayaoqijia/strsim-rattle) | 🟢&nbsp;Core | Levenshtein and Damerau–Levenshtein edit distances. |
| [textwrap-rattle](https://github.com/jiayaoqijia/textwrap-rattle) | 🟢&nbsp;Core | Wraps, fills, indents and dedents text. Proved to lose only spaces at line ends, to fit the width and to break by first fit. |
| [unicode-bidi-rattle](https://github.com/jiayaoqijia/unicode-bidi-rattle) | 🟢&nbsp;Core | Unicode 16 bidirectional text layout through line reordering, with a UTF-8 interface. |
| [unicode-ident-rattle](https://github.com/jiayaoqijia/unicode-ident-rattle) | 🟢&nbsp;Core | Unicode rules for characters that begin or continue identifiers. |
| [unicode-normalization-rattle](https://github.com/jiayaoqijia/unicode-normalization-rattle) | 🟢&nbsp;Core | Canonical and compatibility normalization for Unicode strings. |
| [unicode-segmentation-rattle](https://github.com/jiayaoqijia/unicode-segmentation-rattle) | 🟢&nbsp;Core | Cuts text into grapheme clusters, words and sentences by Unicode Standard Annex 29, for Unicode 18. |
| [unicode-width-rattle](https://github.com/jiayaoqijia/unicode-width-rattle) | 🟢&nbsp;Core | Terminal column widths of characters and texts under Unicode 18, with emoji sequences, flags, ligatures and East Asian context. |
| [unicode_categories-rattle](https://github.com/jiayaoqijia/unicode_categories-rattle) | 🟢&nbsp;Core | General categories of all Unicode 9 characters: letters, digits, marks, punctuation, symbols and separators. |
| [url-rattle](https://github.com/jiayaoqijia/url-rattle) | 🟢&nbsp;Core | Absolute HTTP and HTTPS URLs in a restricted ASCII grammar with stable serialization. |
| [utf8parse-rattle](https://github.com/jiayaoqijia/utf8parse-rattle) | 🟢&nbsp;Core | Incremental UTF-8 decoding one byte at a time. |
| [winnow-rattle](https://github.com/jiayaoqijia/winnow-rattle) | 🟢&nbsp;Core | Parser combinators for text and bytes, each proved to give what one relation says, for any parts. No streaming input or error contexts. |

### Numbers and formats

| Library | Proof | Details |
| --- | --- | --- |
| [alloy-rlp-rattle](https://github.com/jiayaoqijia/alloy-rlp-rattle) | 🟢&nbsp;Core | Canonical RLP encoding and decoding for Ethereum. <!-- site-details: Reads and writes RLP, the encoding of Ethereum’s transactions and blocks, and accepts only the one valid encoding of a value. The derive macros are missing. --> |
| [alloy-sol-types-rattle](https://github.com/jiayaoqijia/alloy-sol-types-rattle) | 🟢&nbsp;Core | The data of Ethereum contract calls. Values and accepted inputs are proved to match one to one, and selectors to be right. |
| [base16ct-rattle](https://github.com/jiayaoqijia/base16ct-rattle) | 🟢&nbsp;Core | Hexadecimal encoding and decoding written without branches on the data, in lower, upper and mixed case. Timing is not proved. |
| [base32-rattle](https://github.com/jiayaoqijia/base32-rattle) | 🟢&nbsp;Core | Base32 encoding and decoding in eleven alphabets, RFC 4648, Crockford and Nix among them. The general round trip is tested. |
| [base62-rattle](https://github.com/jiayaoqijia/base62-rattle) | 🟢&nbsp;Core | Numbers up to 128 bits as base 62 text, in both alphabets. Encoding, decoding, every error and the round trip are proved. |
| [base64-rattle](https://github.com/jiayaoqijia/base64-rattle) | 🟢&nbsp;Core | SIMD Base64 encoding and decoding. |
| [base64ct-rattle](https://github.com/jiayaoqijia/base64ct-rattle) | 🟢&nbsp;Core | Base64 in eight alphabets for keys and other secrets, with no branch or table lookup on the data in the source. Timing is neither proved nor measured. |
| [bech32-rattle](https://github.com/jiayaoqijia/bech32-rattle) | 🟢&nbsp;Core | Bech32, Bech32m and segwit addresses of BIP 173 and BIP 350. Exact strings, bytes, errors and the round trip are proved. |
| [bitstream-io-rattle](https://github.com/jiayaoqijia/bitstream-io-rattle) | 🟢&nbsp;Core | Fields of any number of bits, read and written in both bit orders. Values, errors and the round trip are proved. |
| [borsh-rattle](https://github.com/jiayaoqijia/borsh-rattle) | 🟢&nbsp;Core | Borsh encoding and decoding of integers, strings, vectors, options, results, byte arrays and small tuples. No derive macros, floats or maps. |
| [bs58-rattle](https://github.com/jiayaoqijia/bs58-rattle) | 🟢&nbsp;Core | Base58 with checksums. Variable-time. Use public inputs. <!-- site-details: Base58 text for Bitcoin addresses, Solana keys, and similar formats, with checksums. Not constant-time, so not for secret keys. --> |
| [byteorder-rattle](https://github.com/jiayaoqijia/byteorder-rattle) | 🟢&nbsp;Core | Read and write integers in big-endian or little-endian byte order. |
| [bzip2-rattle](https://github.com/jiayaoqijia/bzip2-rattle) | 🟠&nbsp;Partial | Streaming bzip2 decoder. Bit fields, move-to-front, run expansion and CRC steps proved. Inverse block sorting and stream I/O tested. No encoder or randomized blocks. |
| [chrono-rattle](https://github.com/jiayaoqijia/chrono-rattle) | 🟢&nbsp;Core | Dates, times, spans, UTC offsets, strftime formats and RFC 3339 for the years -262143 to 262142, proved by one definition of the calendar. No local time zones, current time or serde. |
| [ciborium-rattle](https://github.com/jiayaoqijia/ciborium-rattle) | 🟢&nbsp;Core | CBOR header encoding and decoding for all eight major types, including raw floating-point bits. |
| [claxon-rattle](https://github.com/jiayaoqijia/claxon-rattle) | 🟠&nbsp;Partial | FLAC decoding with tags. Checksums, Rice values, predictors and stereo are proved, the reading of the stream is tested. |
| [csv-core-rattle](https://github.com/jiayaoqijia/csv-core-rattle) | 🟢&nbsp;Core | CSV records with a strict byte reader and an always-quoted writer. |
| [data-encoding-rattle](https://github.com/jiayaoqijia/data-encoding-rattle) | 🟢&nbsp;Core | Hexadecimal, base 32 and base 64, or your own alphabet, with one proof of text, bytes, first error and round trip for all. |
| [der-rattle](https://github.com/jiayaoqijia/der-rattle) | 🟢&nbsp;Core | Strict DER for the ASN.1 types of keys and certificates. Proved: each value has one encoding, and every other input is refused. No derive macros. |
| [ethereum_ssz-rattle](https://github.com/jiayaoqijia/ethereum_ssz-rattle) | 🟢&nbsp;Core | Reads and writes SSZ, the encoding of Ethereum’s consensus layer, with its Merkle roots and proofs. |
| [etherparse-rattle](https://github.com/jiayaoqijia/etherparse-rattle) | 🟠&nbsp;Partial | Ethernet, VLAN, IPv4, IPv6 with extensions, ARP, UDP, TCP and ICMP after `etherparse`: a whole packet read exactly as its layers define, and for every slice of bytes each part lies inside it, in order and without overlap; checksums of RFC 1071. No `PacketBuilder`; 1.6 to 7 times the time of Rust to slice a packet, less than Rust for all headers |
| [fast-float2-rattle](https://github.com/jiayaoqijia/fast-float2-rattle) | 🟢&nbsp;Core | f64 and f32 from decimal text, always the nearest float. The grammar, the rounding and the fast path are proved. |
| [fatfs-rattle](https://github.com/jiayaoqijia/fatfs-rattle) | 🟠&nbsp;Partial | Reads and writes FAT12, FAT16 and FAT32 volumes with long names, after `fatfs`, and lets Linux mount them: reads give exactly what a definition of the format gives, for any bytes, damaged or not; on a volume where no two files share a cluster, a written file reads back as written, and all others keep their data; every call ends. No promise about a crash; the mount's answers are tested against Linux's vfat driver, not proved; holds the whole volume in memory |
| [fdt-rattle](https://github.com/jiayaoqijia/fdt-rattle) | 🟢&nbsp;Core | Flattened device tree reader for x86-64 Linux. <!-- site-details: Reads flattened device trees, which tell a kernel or hypervisor which hardware there is. It runs on x86-64 Linux only. --> |
| [form_urlencoded-rattle](https://github.com/jiayaoqijia/form_urlencoded-rattle) | 🟢&nbsp;Core | Parse and serialize URL-encoded form fields. |
| [gguf-rattle](https://github.com/jiayaoqijia/gguf-rattle) | 🟢&nbsp;Core | Reader of GGUF model files, after `gguf_file` of `candle-core`: gives exactly the metadata and tensors of a written definition of the format, or its error, and every tensor lies inside the file, aligned and of the size that its type and shape need; about the speed of Rust. Reads from a slice; no writing and no dequantizing |
| [gif-rattle](https://github.com/jiayaoqijia/gif-rattle) | 🟠&nbsp;Partial | Indexed GIF frame reader and writer. Interlace order, rectangles, color tables and control fields proved. Stream handling tested. No RGBA output or compositing. |
| [gimli-rattle](https://github.com/jiayaoqijia/gimli-rattle) | 🟠&nbsp;Partial | Read and write DWARF compilation units, attributes and source lines. Selected record readers, line arithmetic and output framing proved. Tree assembly and line programs tested. No unwinding. |
| [goblin-rattle](https://github.com/jiayaoqijia/goblin-rattle) | 🟠&nbsp;Partial | Inspect archive members and native ELF, Mach-O and PE metadata. Selected record readers and bounds proved. Archive indexing and table assembly tested. No loader. |
| [half-rattle](https://github.com/jiayaoqijia/half-rattle) | 🟢&nbsp;Core | The 16-bit floats f16 and bf16. Conversions from and to f32 and f64, comparisons and value tests proved. Arithmetic tested. |
| [hex-rattle](https://github.com/jiayaoqijia/hex-rattle) | 🟢&nbsp;Core | Hexadecimal encoding and decoding with SIMD support. |
| [hickory-proto-rattle](https://github.com/jiayaoqijia/hickory-proto-rattle) | 🟢&nbsp;Core | Read and write the 12-byte DNS header and check whether the packet could hold the declared record counts. |
| [hound-rattle](https://github.com/jiayaoqijia/hound-rattle) | 🟠&nbsp;Partial | WAVE sample reader and writer. Integer PCM conversions, RIFF sizes and frame offsets proved. Rust I/O and float handling tested. No RF64 or compression. |
| [hpack-rattle](https://github.com/jiayaoqijia/hpack-rattle) | 🟢&nbsp;Core | Header compression of HTTP/2 (RFC 7541), with the Huffman code in both directions. |
| [httpdate-rattle](https://github.com/jiayaoqijia/httpdate-rattle) | 🟢&nbsp;Core | Parse and format timestamps used in HTTP headers. |
| [image-webp-rattle](https://github.com/jiayaoqijia/image-webp-rattle) | 🟠&nbsp;Partial | WebP decoding, lossy, lossless and with alpha, and lossless encoding. The arithmetic is proved, the stream code tested. No animation. |
| [ipnet-rattle](https://github.com/jiayaoqijia/ipnet-rattle) | 🟢&nbsp;Core | IPv4 and IPv6 prefix, host, and subnet operations. <!-- site-details: IPv4 and IPv6 networks such as 10.0.0.0/8: which addresses they have, their hosts and subnets, and merging lists of them. --> |
| [itoa-rattle](https://github.com/jiayaoqijia/itoa-rattle) | 🟢&nbsp;Core | Format integers as decimal text. |
| [leb128-rattle](https://github.com/jiayaoqijia/leb128-rattle) | 🟢&nbsp;Core | Encode and decode variable-length integers in LEB128. |
| [lexical-core-rattle](https://github.com/jiayaoqijia/lexical-core-rattle) | 🟢&nbsp;Core | Integers up to 64 bits and floats, read from decimal text and written to it, with exact errors and their places. Default format only. |
| [libm-rattle](https://github.com/jiayaoqijia/libm-rattle) | 🟠&nbsp;Partial | The C math functions. 18 exact ones such as sqrt and floor are proved, 66 others give the bits of the Rust crate in tests. |
| [lz4_flex-rattle](https://github.com/jiayaoqijia/lz4_flex-rattle) | 🟢&nbsp;Core | Raw LZ4 blocks with bounded decoding and overlapping matches. |
| [lzma-rust2-rattle](https://github.com/jiayaoqijia/lzma-rust2-rattle) | 🟠&nbsp;Partial | Decodes LZMA, LZMA2 and .xz: .lzma files and LZMA2 proved exact against the specification for every input, and the parts of .xz. How a whole .xz file is joined is tested. No encoder. |
| [miniz_oxide-rattle](https://github.com/jiayaoqijia/miniz_oxide-rattle) | 🟠&nbsp;Partial | Raw DEFLATE and zlib streams. Huffman construction, bit operations and history updates proved. Rust buffer coordination tested. Fixed-code encoder only. |
| [num-bigint-rattle](https://github.com/jiayaoqijia/num-bigint-rattle) | 🟢&nbsp;Core | Arbitrary-precision integer arithmetic. Not constant-time, so not for secret keys. |
| [num-integer-rattle](https://github.com/jiayaoqijia/num-integer-rattle) | 🟢&nbsp;Core | Floor and ceiling division, gcd, lcm, multiples, averages and roots, proved for every value of all twelve integer types. |
| [num-rational-rattle](https://github.com/jiayaoqijia/num-rational-rattle) | 🟢&nbsp;Core | Exact fractions of 32, 64 and 128-bit integers and of any size, proved: arithmetic, order, rounding, text. No floats. |
| [num-traits-rattle](https://github.com/jiayaoqijia/num-traits-rattle) | 🟠&nbsp;Partial | Numeric traits for primitive and wrapping integers. Floating-point types are missing. |
| [object-rattle](https://github.com/jiayaoqijia/object-rattle) | 🟠&nbsp;Partial | Read ELF, Mach-O, COFF and PE metadata and write x86 ELF and COFF data objects. Selected record readers and emitters are proved. File traversal and multi-section layout are tested. |
| [ordered-float-rattle](https://github.com/jiayaoqijia/ordered-float-rattle) | 🟠&nbsp;Partial | OrderedFloat and NotNan for f64: a total order, equality, hashing and arithmetic, all proved. No f32, printing or parsing. |
| [parity-scale-codec-rattle](https://github.com/jiayaoqijia/parity-scale-codec-rattle) | 🟢&nbsp;Core | The SCALE codec of Substrate and Polkadot. Each value is proved to have one encoding, and nothing else to be accepted. No derives. |
| [pem-rattle](https://github.com/jiayaoqijia/pem-rattle) | 🟢&nbsp;Core | Canonical PEM encoding and parsing for one headerless block with CRLF line endings. |
| [percent-encoding-rattle](https://github.com/jiayaoqijia/percent-encoding-rattle) | 🟢&nbsp;Core | Percent-escape and unescape URL bytes. |
| [png-rattle](https://github.com/jiayaoqijia/png-rattle) | 🟠&nbsp;Partial | PNG decoding of every color type and depth with Adam7, and encoding. Filters, sizes and pixels are proved, the chunk code is tested. |
| [postcard-rattle](https://github.com/jiayaoqijia/postcard-rattle) | 🟢&nbsp;Core | Postcard codecs for signed and unsigned 64-bit integers, byte slices and UTF-8 strings. |
| [qoi-rattle](https://github.com/jiayaoqijia/qoi-rattle) | 🟢&nbsp;Core | QOI image encoding and decoding for packed RGB and RGBA, including runs and color differences. |
| [qpack-rattle](https://github.com/jiayaoqijia/qpack-rattle) | 🟢&nbsp;Core | Stateless QPACK header compression for HTTP/3 with the RFC 9204 static table and Huffman coding. |
| [qrcode-rattle](https://github.com/jiayaoqijia/qrcode-rattle) | 🟠&nbsp;Partial | QR codes of versions 1 to 40, as text or SVG. Error correction and data bits are proved, placement and masks tested. |
| [quick-xml-rattle](https://github.com/jiayaoqijia/quick-xml-rattle) | 🟢&nbsp;Core | Pull UTF-8 XML events from slices or chunks, resolve namespaces and write bounded output. No full document validation. Deep or wide inputs can take quadratic time. |
| [rand_core-rattle](https://github.com/jiayaoqijia/rand_core-rattle) | 🟢&nbsp;Core | Random-generator traits, seed expansion, and block buffering. It makes no random numbers itself. |
| [raptorq-rattle](https://github.com/jiayaoqijia/raptorq-rattle) | 🟠&nbsp;Partial | Restores data from any large enough set of packets (RFC 6330). A block that decodes is proved to be the original. Slow. |
| [rattle-compression](https://github.com/alexvresearch/rattle-compression) | 🟢&nbsp;Core | Six compression formats with proved round trips and tested interoperability. <!-- site-details: DEFLATE, GZIP, zlib, Snappy, LZ4 and Zstandard. Readers follow the format specifications in the library and writers preserve the input on decoding. Tests compare other implementations. --> |
| [rattle-machine-learning](https://github.com/alexvresearch/rattle-machine-learning) | 🟢&nbsp;Core | Classical ML with proved results for fitting, prediction, and evaluation. <!-- site-details: Classical machine learning with proved results for fitting, clustering, predictions, pipelines, and cross-validation. Contracts specify the floating-point operations and their order. --> |
| [rattle-protobuf](https://github.com/IbraheemNofal/rattle-protobuf) | 🟠&nbsp;Partial | Protobuf wire decoder with a proof for variable-length integers. <!-- site-details: Protocol Buffers wire decoder with a result proof for variable-length integers and reference tests for message traversal. --> |
| [rattle-sparse-matrices](https://github.com/alexvresearch/rattle-sparse-matrices) | 🟢&nbsp;Core | Sparse products and solvers with proved floating-point steps and no convergence guarantee. <!-- site-details: Sparse matrix operations and linear solvers. Proofs specify the floating-point operations and stopping rules. Tests measure accuracy. Iterative solvers may stop before convergence. --> |
| [rattle-statistics](https://github.com/alexvresearch/rattle-statistics) | 🟢&nbsp;Core | Distributions, hypothesis tests and confidence intervals with proved floating-point steps and tested accuracy. <!-- site-details: Proofs specify the floating-point operations for distributions, hypothesis tests and confidence intervals. Tests measure numerical accuracy. --> |
| [rattle-tensor](https://github.com/alexvresearch/rattle-tensor) | 🟢&nbsp;Core | Tensor operations and neural-network layers with proved floating-point steps. Derivative accuracy and training behavior are tested. <!-- site-details: Broadcasting, matrix products, automatic differentiation, layers, and optimizers. Contracts specify the order and rounding of operations. Tests check numerical behavior. The proofs do not establish real-number derivatives or convergence. --> |
| [rattle-timezones](https://github.com/alexvresearch/rattle-timezones) | 🟢&nbsp;Core | Time zone conversions with proofs that local times map to exactly the matching UTC instants. <!-- site-details: Finds every UTC instant for a local time exactly once, including skipped and repeated hours. Tests compare the bundled IANA zone data with Python. --> |
| [RattleStack Core](https://github.com/rattle-stack/core) | 🟠&nbsp;Partial | Wire-format helpers with proved bounds and unchanged cursors or buffers on short operations. Numerical accuracy is sampled in tests. <!-- site-details: Selectable Bazel targets for framing, byte order, text, queues, and numerical helpers. Contracts cover retry-safe reads and writes when input or space runs out. Tests sample numerical accuracy. --> |
| [reed-solomon-erasure-rattle](https://github.com/jiayaoqijia/reed-solomon-erasure-rattle) | 🟢&nbsp;Core | Reed-Solomon recovery from any k intact shards in a GF(256) stripe of up to 256 shards. <!-- site-details: Proved systematic encoding, acceptance of valid stripes and recovery after known erasures. Tested rejection of inconsistent parity and comparisons with Rust. No detection of silent corruption from k rows or 16-bit field. --> |
| [rmp-rattle](https://github.com/jiayaoqijia/rmp-rattle) | 🟢&nbsp;Core | MessagePack headers with borrowed string and byte payloads. <!-- site-details: MessagePack length headers for maps, arrays, strings and binary data, with borrowed string and byte payloads. --> |
| [ruint-rattle](https://github.com/jiayaoqijia/ruint-rattle) | 🟢&nbsp;Core | Unsigned integers of 256 bits, as Ethereum uses them. Not constant-time, so not for secret keys. |
| [rust_decimal-rattle](https://github.com/jiayaoqijia/rust_decimal-rattle) | 🟢&nbsp;Core | 96-bit decimals for money: plus, minus, times, order, seven ways of rounding and text are proved. Division and parsing are tested. |
| [ruzstd-rattle](https://github.com/jiayaoqijia/ruzstd-rattle) | 🟠&nbsp;Partial | Decodes Zstandard. Safe and bounded for every file, with the steps proved against RFC 8878. That they join into the whole frame is tested. |
| [safetensors-rattle](https://github.com/jiayaoqijia/safetensors-rattle) | 🟢&nbsp;Core | The file format for AI models: a reader proved to accept exactly the valid files and to stay inside them, and the writer. No loading from disk yet. |
| [semver-rattle](https://github.com/jiayaoqijia/semver-rattle) | 🟢&nbsp;Core | Semantic versions and Cargo-style version constraints. |
| [serde_json-rattle](https://github.com/jiayaoqijia/serde_json-rattle) | 🟢&nbsp;Core | Owned JSON reader and writer with a proved value round trip. Raw validation also supported. <!-- site-details: Read and write owned JSON with a proved value round trip. Numbers retain their spelling and the last value wins for duplicate keys. Typed navigation is tested. No streaming or Serde integration. --> |
| [sfv-rattle](https://github.com/jiayaoqijia/sfv-rattle) | 🟢&nbsp;Core | Reads and writes structured HTTP header values (RFC 9651), as in `Priority` and `Signature-Input`. |
| [smoltcp-rattle](https://github.com/jiayaoqijia/smoltcp-rattle) | 🟠&nbsp;Partial | A TCP/IP stack for small devices. The sockets and formats are proved, the interface that moves packets is tested. IPv4 only there. |
| [snap-rattle](https://github.com/jiayaoqijia/snap-rattle) | 🟢&nbsp;Core | Snappy compression. Round trips are proved. Exact bytes are tested. <!-- site-details: Snappy compression, for single blocks and framed streams. Compressed data is proved to decompress to the input, but its exact bytes are only tested. The stream reader and writer are missing. --> |
| [tar-rattle](https://github.com/jiayaoqijia/tar-rattle) | 🟠&nbsp;Partial | Streaming tar reader and writer. Header fields, alignment and byte accounting proved. Rust I/O and local metadata handling tested. No extraction. |
| [tdigest-rattle](https://github.com/jiayaoqijia/tdigest-rattle) | 🟠&nbsp;Partial | Estimates percentiles of a stream in little memory. The count, the least and greatest value and the size are proved, the estimates only tested. |
| [time-rattle](https://github.com/jiayaoqijia/time-rattle) | 🟢&nbsp;Core | Dates, times, UTC offsets and durations for the years -9999 to 9999. Calendar, arithmetic, order and written text are proved. |
| [toml-rattle](https://github.com/jiayaoqijia/toml-rattle) | 🟠&nbsp;Partial | TOML 1.0 document reader. Proofs cover token and table operations. Whole documents are tested. <!-- site-details: TOML 1.0 document reader with proofs for string decoding, scalar syntax, integer readback and table operations. The full reader passed 679 toml-test cases. Paths are limited to 256 edges. No document writer or Serde. --> |
| [ttf-parser-rattle](https://github.com/jiayaoqijia/ttf-parser-rattle) | 🟠&nbsp;Partial | TrueType and OpenType fonts: no font can make the reader panic, leave its data or run for ever. The shapes of glyphs are tested, not proved. No variable fonts. |
| [tungstenite-rattle](https://github.com/jiayaoqijia/tungstenite-rattle) | 🟠&nbsp;Partial | WebSocket client and server. Frame and message transitions are proved. HTTP upgrades and stream I/O are tested. No TLS or extensions. |
| [uuid-rattle](https://github.com/jiayaoqijia/uuid-rattle) | 🟢&nbsp;Core | UUID handling based on RFC 9562. |
| [wasmparser-rattle](https://github.com/jiayaoqijia/wasmparser-rattle) | 🟢&nbsp;Core | Incremental WebAssembly core reader. Parser transitions and bounded scalar validation with memories, tables and indirect calls proved. No components, SIMD or general reference signatures. |
| [weezl-rattle](https://github.com/jiayaoqijia/weezl-rattle) | 🟠&nbsp;Partial | Incremental LZW encoding and decoding. Dictionary steps, width changes and bit packing proved. Rust buffer handling tested. No image containers. |
| [x509-cert-rattle](https://github.com/jiayaoqijia/x509-cert-rattle) | 🟠&nbsp;Partial | X.509 certificates read and written in DER, each proved to have exactly one encoding. No checking of signatures, chains or dates, and no website names yet. |
| [zip-rattle](https://github.com/jiayaoqijia/zip-rattle) | 🟠&nbsp;Partial | ZIP archives with stored and DEFLATE members, read by name or index and written as a stream. Record fields, extents, limits and CRC proved. Archive handling tested. No ZIP64 or encryption. |
| [zmij-rattle](https://github.com/jiayaoqijia/zmij-rattle) | 🟢&nbsp;Core | Format floating-point numbers as the shortest decimal strings that round-trip. |
| [zune-jpeg-rattle](https://github.com/jiayaoqijia/zune-jpeg-rattle) | 🟠&nbsp;Partial | Baseline and progressive JPEG to RGB or gray. Every step that decides a pixel is proved, and the decoder around it is memory-safe and tested. |

## Contributing

Use the [inclusion request form](https://github.com/alt-research/awesome-rattle/issues/new?template=01-request-inclusion.yml) to suggest a project. See the [contribution guide](CONTRIBUTING.md) for source review, pull requests, and corrections.

## License

[CC0 1.0 Universal](LICENSE) applies to the original material in this repository. Linked projects and cited sources are governed by their own terms.
