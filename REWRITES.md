# Rust library rewrites

This board coordinates one batch of 100 Rattle ports. **11 listed · 6 in progress · 79 open · 4 need review.** These counts are separate from the [library catalog](README.md#libraries). An open row means nobody has claimed it here. A port may already exist elsewhere.

## Pick a library

1. Pull the latest `master`. Choose an **Open** row and search the catalog, existing projects and open pull requests for the crate name. **Check first** rows need an upstream choice or an overlap review.
2. Claim one row in a small pull request. Set it to **In progress**, enter a public handle or unique work label, and describe the crate’s main use. Confirm the claim on `master` before starting so two contributors can work in parallel without duplicating a port.
3. Update the same row at each milestone. Say what is proved, what is only tested and what remains. Keep private links, local paths, credentials and machine details out of this file. If you stop, leave a handoff and release the claim.
4. When the core use is covered, follow the [contribution guide](CONTRIBUTING.md) for review. Mark a row **Listed** with a public source link only when the catalog entry lands. State limits even for listed work.

Keep numbers stable, update the counts above and preserve other contributors’ claims. A listing describes the scope actually available. It does not promise full compatibility.

## Protocols and parsers

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 1 | [cookie](https://github.com/jiayaoqijia/cookie-rattle) | Listed | jiayaoqijia | Single strict cookie pair. |
| 2 | [mime](https://github.com/jiayaoqijia/mime-rattle) | Listed | jiayaoqijia | Parameter-free media type. |
| 3 | [hickory-proto](https://github.com/jiayaoqijia/hickory-proto-rattle) | Listed | jiayaoqijia | DNS header only. |
| 4 | `quinn-proto` | In progress | jiayaoqijia / quinn | Checked input budgets and both handshake confirmation transitions. Tested 15 protected exchanges. Reusable endpoint integration remains. |
| 5 | `h2` | Check first | — | Compare the Rust crate’s API with the existing [HTTP/2 client and server](https://github.com/by77er/rattle-h2) before claiming. |
| 6 | [tungstenite-rattle](https://github.com/jiayaoqijia/tungstenite-rattle) | Listed | jiayaoqijia | WebSocket client and server. Frame and message transitions proved. HTTP upgrades and partial I/O tested, without TLS or extensions. |
| 7 | [quick-xml-rattle](https://github.com/jiayaoqijia/quick-xml-rattle) | Listed | jiayaoqijia | UTF-8 XML pull reader and bounded writer. Namespace and event transitions proved. Chunk partitions tested. No full document validation. |
| 8 | [wasmparser-rattle](https://github.com/jiayaoqijia/wasmparser-rattle) | Listed | jiayaoqijia | Incremental WebAssembly core reader. Parser transitions and bounded scalar validation proved. Upstream agreement tested. No components or SIMD. |
| 9 | [object-rattle](https://github.com/jiayaoqijia/object-rattle) | Listed | jiayaoqijia | Read ELF, thin Mach-O, COFF and PE metadata. Write x86 ELF and COFF data objects. Selected records proved. Traversal and multi-section layout tested. |
| 10 | [goblin-rattle](https://github.com/jiayaoqijia/goblin-rattle) | Listed | jiayaoqijia | Inspect archive members and ELF, Mach-O and PE metadata. Selected records proved. Table assembly and name lookup tested. No loader. |
| 11 | [gimli-rattle](https://github.com/jiayaoqijia/gimli-rattle) | Listed | jiayaoqijia | Read and write DWARF trees and source line programs. Selected records, line arithmetic and framing proved. Tree assembly and program execution tested. |

## Compression and archives

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 12 | [weezl-rattle](https://github.com/jiayaoqijia/weezl-rattle) | Listed | jiayaoqijia | Raw LZW encoding and decoding. Dictionary steps, width changes and packing proved. Buffer handling tested. No image containers. |
| 13 | [tar-rattle](https://github.com/jiayaoqijia/tar-rattle) | Listed | jiayaoqijia | Streaming tar reads and writes. Header fields, alignment and accounting proved. Rust I/O and metadata handling tested. No extraction. |
| 14 | `miniz_oxide` | In progress | jiayaoqijia / deflate-stream | Raw DEFLATE and zlib streams in caller buffers. Proved bit operations, Huffman construction and history updates. Tested 2,640 decode schedules and 660 round trips. |
| 15 | `bzip2` | In progress | jiayaoqijia / bz-decoder | Checked move-to-front, run expansion steps and CRC updates. Tested bounded decoding against Rust, including concatenated streams. Block sort reversal is tested only. |
| 16 | `lzma-rs` | Check first | — | Confirm upstream maintenance and compare the existing [XZ and LZMA2 implementation](https://github.com/babang1da/rattle-gz) before claiming. |
| 17 | `ruzstd` | Check first | — | Check existing Zstandard decoders for overlap. |
| 18 | `zip` | In progress | jiayaoqijia / zip-seek | Read ZIP entries on demand by name or index from a seekable source. Write incrementally and check data descriptors. No filesystem extraction. |

## Images and audio

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 19 | `hound` | In progress | jiayaoqijia / wave-io | Read and write WAV samples incrementally. Check PCM conversion, IEEE float bits, channel alignment and RIFF chunk sizes. |
| 20 | `gif` | In progress | jiayaoqijia / gif-frames | Read and write indexed GIF frames. Check palette bounds, interlacing, extensions and frame dimensions. |
| 21 | `png` | Open | — | — |
| 22 | `claxon` | Open | — | — |
| 23 | `zune-jpeg` | Open | — | — |
| 24 | `image-webp` | Open | — | — |

## Cryptography

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 25 | `chacha20poly1305` | Open | — | Check overlap with openssl-rattle. |
| 26 | `aes-gcm` | Open | — | Check overlap with openssl-rattle. |
| 27 | `rand_chacha` | Open | — | — |
| 28 | `aes-gcm-siv` | Open | — | — |
| 29 | `p384` | Open | — | — |
| 30 | `subtle` | Open | — | Value semantics only. No timing claim. |
| 31 | `bcrypt` | Open | — | — |
| 32 | `sm3` | Open | — | — |
| 33 | `sm4` | Open | — | — |
| 34 | `hpke` | Open | — | — |
| 35 | `vsss-rs` | Open | — | — |
| 36 | `rsa` | Open | — | — |
| 37 | `x448` | Open | — | — |
| 38 | `frost` | Open | — | Select the upstream crate and scope. |

## Numbers and time

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 39 | `time` | Open | — | Calendar support. Choose one of time or jiff. |
| 40 | `half` | Open | — | — |
| 41 | `num-integer` | Open | — | — |
| 42 | `num-rational` | Open | — | — |
| 43 | `ryu` | Open | — | Compare the scope with zmij. |
| 44 | `fast-float2` | Open | — | — |
| 45 | `lexical-core` | Open | — | — |
| 46 | `rust_decimal` | Open | — | — |
| 47 | `ordered-float` | Open | — | — |
| 48 | `crypto-bigint` | Open | — | — |
| 49 | `libm` | Open | — | — |

## Collections

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 50 | `slotmap` | Open | — | — |
| 51 | `priority-queue` | Open | — | — |
| 52 | `heapless` | Open | — | — |
| 53 | `ringbuf` | Open | — | — |
| 54 | `bitvec` | Open | — | Distinct from bit-vec. |
| 55 | `radix_trie` | Open | — | — |
| 56 | `fst` | Open | — | — |
| 57 | `petgraph` | Open | — | — |
| 58 | `hashbrown` | Open | — | — |
| 59 | `im` | Open | — | — |
| 60 | `tdigest` | Open | — | — |
| 61 | `hyperloglogplus` | Open | — | — |
| 62 | `rstar` | Open | — | — |

## Text and search

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 63 | `unicode-width` | Open | — | — |
| 64 | `bstr` | Open | — | — |
| 65 | `encoding_rs` | Open | — | — |
| 66 | `similar` | Open | — | — |
| 67 | `globset` | Open | — | — |
| 68 | `textwrap` | Open | — | — |
| 69 | `regex-automata` | Open | — | Start with matching. |
| 70 | `pulldown-cmark` | Open | — | — |

## Hashes and codes

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 71 | `wyhash` | Open | — | — |
| 72 | `highway` | Open | — | — |
| 73 | `ahash` | Open | — | — |
| 74 | `qrcode` | Open | — | — |
| 75 | `raptorq` | Open | — | — |

## Blockchain

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 76 | `bech32` | Open | — | — |
| 77 | `borsh` | Open | — | — |
| 78 | `rs_merkle` | Open | — | — |
| 79 | `bip39` | Open | — | — |
| 80 | `bip32` | Open | — | — |
| 81 | `alloy-sol-types` | Open | — | — |
| 82 | `parity-scale-codec` | Open | — | — |
| 83 | `poseidon` | Open | — | Select a maintained crate. |
| 84 | `schnorrkel` | Open | — | — |

## Systems

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 85 | `linked_list_allocator` | Open | — | — |
| 86 | `virtio-queue` | Open | — | — |
| 87 | `write-ahead log` | Check first | — | Choose a maintained write-ahead log crate. |
| 88 | `redb` | Open | — | — |
| 89 | `smoltcp` | Open | — | — |
| 90 | `raft` | Open | — | — |

## Additional candidates

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 91 | `data-encoding` | Open | — | — |
| 92 | `base32` | Open | — | — |
| 93 | `base62` | Open | — | — |
| 94 | `base16ct` | Open | — | — |
| 95 | `bitstream-io` | Open | — | — |
| 96 | `smallstr` | Open | — | — |
| 97 | `itertools` | Open | — | — |
| 98 | `rand_pcg` | Open | — | — |
| 99 | `pathdiff` | Open | — | — |
| 100 | `unicode_categories` | Open | — | — |
