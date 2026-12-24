# Rust library rewrites

This board coordinates one batch of 100 Rattle ports. **94 are listed, 0 are in progress, 0 are open, and 6 need review.** These counts are separate from the [library catalog](README.md#libraries). An open row means nobody has claimed it here. A port may already exist elsewhere.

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
| 4 | `quinn-proto` | Check first | — | Reviewed 23 Dec: not claimed. A complete tested engine exists in [quic-rattle](https://github.com/jiayaoqijia/quic-rattle). A second one is worth it only with proofs of the whole connection. |
| 5 | `h2` | Check first | — | Reviewed 23 Dec: not claimed. [rattle-h2](https://github.com/by77er/rattle-h2) has a server and a client with proofs, and [hpack-rattle](https://github.com/jiayaoqijia/hpack-rattle) the header compression. |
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
| 14 | [miniz_oxide-rattle](https://github.com/jiayaoqijia/miniz_oxide-rattle) | Listed | jiayaoqijia | Raw DEFLATE and zlib streams. Bit operations, Huffman construction and history updates proved. Buffer coordination tested. Fixed-code encoder only. |
| 15 | [bzip2-rattle](https://github.com/jiayaoqijia/bzip2-rattle) | Listed | jiayaoqijia | Streaming bzip2 decoder. Bit fields, move-to-front, run expansion and CRC steps proved. Rust stream handling and inverse block sorting tested. No encoder or randomized blocks. |
| 16 | [lzma-rust2-rattle](https://github.com/jiayaoqijia/lzma-rust2-rattle) | Listed | jiayaoqijia | The maintained crate `lzma-rust2` in place of `lzma-rs`: LZMA, LZMA2 and .xz decoding. .lzma and LZMA2 are proved exact; how a whole .xz file is joined is tested. No encoder and no BCJ or delta filters. |
| 17 | [ruzstd-rattle](https://github.com/jiayaoqijia/ruzstd-rattle) | Listed | jiayaoqijia | Decoding that always ends within the given space, with its steps proved against RFC 8878. The whole frame is tested. No encoder or dictionaries. |
| 18 | [zip-rattle](https://github.com/jiayaoqijia/zip-rattle) | Listed | jiayaoqijia | Seekable ZIP32 reads and streamed writes, stored and DEFLATE. Record fields, extents, limits and CRC proved. Archive handling tested. No ZIP64, encryption or extraction. |

## Images and audio

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 19 | [hound-rattle](https://github.com/jiayaoqijia/hound-rattle) | Listed | jiayaoqijia | PCM and float WAVE streams. Integer conversion, RIFF sizes and frame offsets proved. Stream I/O tested in both directions. No compression or RF64. |
| 20 | [gif-rattle](https://github.com/jiayaoqijia/gif-rattle) | Listed | jiayaoqijia | Indexed GIF frames in both directions. Interlace order, rectangles, color tables and control fields proved. Stream handling tested. No RGBA output or compositing. |
| 21 | [png-rattle](https://github.com/jiayaoqijia/png-rattle) | Listed | jiayaoqijia | Filters, sizes, samples, palettes, transparency and Adam7 merging proved. Chunk code tested. No APNG or interlaced writing. |
| 22 | [claxon-rattle](https://github.com/jiayaoqijia/claxon-rattle) | Listed | jiayaoqijia | Checksums, Rice values, predictors and stereo proved. Stream reading tested: 3,000 of 3,000 files as the crate. Whole file in memory. |
| 23 | [zune-jpeg-rattle](https://github.com/jiayaoqijia/zune-jpeg-rattle) | Listed | jiayaoqijia | Baseline and progressive images. The steps that decide a pixel are proved, markers and damage recovery tested. 3 to 8 times slower than the crate. |
| 24 | [image-webp-rattle](https://github.com/jiayaoqijia/image-webp-rattle) | Listed | jiayaoqijia | Transforms, predictions, loop filters, colors and alpha proved. Stream code tested on 107,000 images. No animation or lossy writing. |

## Cryptography

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 25 | [chacha20poly1305-rattle](https://github.com/jiayaoqijia/chacha20poly1305-rattle) | Listed | jiayaoqijia | Sealing, opening and refusal of altered messages proved against RFC 8439, also with the 24-byte nonce. No claim about timing. |
| 26 | [aes-gcm-rattle](https://github.com/jiayaoqijia/aes-gcm-rattle) | Listed | jiayaoqijia | Sealing, opening and refusal of altered messages proved against SP 800-38D and FIPS 197. 96-bit nonces. No claim about timing. |
| 27 | [rand_chacha-rattle](https://github.com/jiayaoqijia/rand_chacha-rattle) | Listed | jiayaoqijia | Every word, seek, stream and fill proved for all seeds, with the traits of rand_core. Seeds are not erased. |
| 28 | [aes-gcm-siv-rattle](https://github.com/jiayaoqijia/aes-gcm-siv-rattle) | Listed | jiayaoqijia | Sealing, opening and refusing proved against RFC 8452 for all keys and messages. No aead traits, no AES instructions. |
| 29 | [p384-rattle](https://github.com/jiayaoqijia/p384-rattle) | Listed | jiayaoqijia | Reading keys and signatures and verifying them proved against FIPS 186-5. The group law is not proved. No signing, since the code is not constant-time. |
| 30 | [subtle-rattle](https://github.com/jiayaoqijia/subtle-rattle) | Listed | jiayaoqijia | Equality, order, selection and CtOption proved for all values, written with masks. No claim about compiled timing. |
| 31 | [bcrypt-rattle](https://github.com/jiayaoqijia/bcrypt-rattle) | Listed | jiayaoqijia | Hash, text format and password check proved. Random salts tested. Timing depends on the password. |
| 32 | [sm3-rattle](https://github.com/jiayaoqijia/sm3-rattle) | Listed | jiayaoqijia | Digest and streaming proved against GB/T 32905-2016. HMAC and state serialization are missing. |
| 33 | [sm4-rattle](https://github.com/jiayaoqijia/sm4-rattle) | Listed | jiayaoqijia | Key expansion, encryption and decryption proved against GB/T 32907-2016. The round trip is tested. No modes of operation. |
| 34 | [hpke-rattle](https://github.com/jiayaoqijia/hpke-rattle) | Listed | jiayaoqijia | All four modes proved against RFC 9180, and that the receiver opens what the sender sealed. X25519 and HKDF-SHA256 only. |
| 35 | [vsss-rs-rattle](https://github.com/jiayaoqijia/vsss-rs-rattle) | Listed | jiayaoqijia | Shamir sharing proved, secrecy included. The check by Feldman proved given the group laws. No Pedersen or 8-bit fields. |
| 36 | [rsa-rattle](https://github.com/jiayaoqijia/rsa-rattle) | Listed | jiayaoqijia | Signing and checking with PKCS#1 v1.5 and PSS proved against RFC 8017. No encryption, key generation, PEM or blinding. |
| 37 | [x448-rattle](https://github.com/jiayaoqijia/x448-rattle) | Listed | jiayaoqijia | The function of RFC 7748 proved for every input, and all-zero secrets refused. That both sides agree is tested. Wipes nothing. |
| 38 | [frost-ristretto255-rattle](https://github.com/jiayaoqijia/frost-ristretto255-rattle) | Listed | jiayaoqijia | Dealing, signing and aggregating proved against RFC 9591, and that honest signers succeed. No distributed key generation or refreshing. |

## Numbers and time

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 39 | [time-rattle](https://github.com/jiayaoqijia/time-rattle) | Listed | jiayaoqijia | Calendar, Unix time, offsets, arithmetic, order and writing RFC 3339 and 2822 proved. Reading text tested. No custom formats. |
| 40 | [half-rattle](https://github.com/jiayaoqijia/half-rattle) | Listed | jiayaoqijia | Correct rounding of all eight conversions and the comparisons proved. Arithmetic tested. Text formatting and slice conversions are missing. |
| 41 | [num-integer-rattle](https://github.com/jiayaoqijia/num-integer-rattle) | Listed | jiayaoqijia | Division, gcd, lcm, multiples, averages and roots proved for all twelve integer types. No binomial or extended_gcd. |
| 42 | [num-rational-rattle](https://github.com/jiayaoqijia/num-rational-rattle) | Listed | jiayaoqijia | Arithmetic, order, rounding, text and BigRational proved to give the true values. No floats, Rem or Hash. |
| 43 | `ryu` | Check first | — | Reviewed 23 Dec: not claimed. [zmij-rattle](https://github.com/jiayaoqijia/zmij-rattle) writes the same shortest texts, apart from the plus sign in an exponent. |
| 44 | [fast-float2-rattle](https://github.com/jiayaoqijia/fast-float2-rattle) | Listed | jiayaoqijia | The bytes that are read and the nearest float proved for every text, also on the fast path. Long texts take twice as long as in Rust. |
| 45 | [lexical-core-rattle](https://github.com/jiayaoqijia/lexical-core-rattle) | Listed | jiayaoqijia | Reading and writing of integers up to 64 bits, f32 and f64 proved, with the errors and their places. Default decimal format only. |
| 46 | [rust_decimal-rattle](https://github.com/jiayaoqijia/rust_decimal-rattle) | Listed | jiayaoqijia | Sums, products, order, rounding, conversions and text proved for every value. Division and reading from text tested. |
| 47 | [ordered-float-rattle](https://github.com/jiayaoqijia/ordered-float-rattle) | Listed | jiayaoqijia | Order, equality, hashing and arithmetic of OrderedFloat and NotNan proved for f64. No f32 or num-traits. |
| 48 | [crypto-bigint-rattle](https://github.com/jiayaoqijia/crypto-bigint-rattle) | Listed | jiayaoqijia | Arithmetic, division, modular arithmetic, Montgomery form and bytes proved. No inverses or constant-time division yet. |
| 49 | [libm-rattle](https://github.com/jiayaoqijia/libm-rattle) | Listed | jiayaoqijia | 18 exact functions proved. sin, exp, log, pow and 62 more only tested, 19 of them on every 32-bit float. No erf or gamma. |

## Collections

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 50 | [slotmap-rattle](https://github.com/jiayaoqijia/slotmap-rattle) | Listed | jiayaoqijia | SlotMap with the default key: removed keys never find a value again, and no key is given twice. Other maps are missing. |
| 51 | [priority-queue-rattle](https://github.com/jiayaoqijia/priority-queue-rattle) | Listed | jiayaoqijia | pop, peek, push, change_priority and remove proved for any items, order and hash function. No DoublePriorityQueue. |
| 52 | [heapless-rattle](https://github.com/jiayaoqijia/heapless-rattle) | Listed | jiayaoqijia | Vec, String, Deque, LinearMap and BinaryHeap proved for every element type and capacity. No IndexMap, spsc or pools. |
| 53 | `ringbuf` | Check first | — | Reviewed 23 Dec: open to anyone who wants to prove a lock-free queue between two threads. [rattle-ringbuf](https://github.com/telotonet/rattle-ringbuf) has the single-threaded form. |
| 54 | [bitvec-rattle](https://github.com/jiayaoqijia/bitvec-rattle) | Listed | jiayaoqijia | BitVec, and views of u8 to u64 words in both orders, read and write, proved. BitVec itself has one word size and order. |
| 55 | [radix_trie-rattle](https://github.com/jiayaoqijia/radix_trie-rattle) | Listed | jiayaoqijia | The tree itself, with insertion, removal and longest-prefix lookups, proved for every key. No iteration or listing of the keys under a prefix. |
| 56 | [fst-rattle](https://github.com/jiayaoqijia/fst-rattle) | Listed | jiayaoqijia | Building, lookups and ordered streams proved over the bytes, safe on any buffer. That a lookup gives the inserted value is tested, not proved yet. |
| 57 | [petgraph-rattle](https://github.com/jiayaoqijia/petgraph-rattle) | Listed | jiayaoqijia | Searches, topological order and shortest paths proved. That the last two end is tested. Directed only, nothing can be removed. |
| 58 | [hashbrown-rattle](https://github.com/jiayaoqijia/hashbrown-rattle) | Listed | jiayaoqijia | HashMap and HashSet proved to act as a mathematical map for every steady hasher. No iter_mut, retain, set algebra or SIMD. |
| 59 | [im-rattle](https://github.com/jiayaoqijia/im-rattle) | Listed | jiayaoqijia | HashMap with shared nodes proved for every key and hasher. Vector, OrdMap, the sets and iterators are missing. |
| 60 | [tdigest-rattle](https://github.com/jiayaoqijia/tdigest-rattle) | Listed | jiayaoqijia | Counting, extremes, merging and the size of a digest proved in IEEE floats. The percentile estimates between the ends are only tested. |
| 61 | [hyperloglogplus-rattle](https://github.com/jiayaoqijia/hyperloglogplus-rattle) | Listed | jiayaoqijia | What a sketch holds proved: order and repeats do not matter, a merge is the union. The estimate tested. No HyperLogLogPF. |
| 62 | [rstar-rattle](https://github.com/jiayaoqijia/rstar-rattle) | Listed | jiayaoqijia | Insertion, removal, box search and nearest neighbor proved for 2D integer points. That calls end is tested. No rectangles or bulk load. |

## Text and search

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 63 | [unicode-width-rattle](https://github.com/jiayaoqijia/unicode-width-rattle) | Listed | jiayaoqijia | Widths of all characters and texts proved against the crate rules, on its Unicode 18 data. The function char_iter_width is missing. |
| 64 | [bstr-rattle](https://github.com/jiayaoqijia/bstr-rattle) | Listed | jiayaoqijia | Decoding from both ends, lossy text, search, splitting, lines, trimming and replacing proved for all bytes. Functions, no BString. |
| 65 | [encoding_rs-rattle](https://github.com/jiayaoqijia/encoding_rs-rattle) | Listed | jiayaoqijia | Decoding, encoding and labels proved for 33 of 40 encodings. The seven East Asian ones and streaming are missing. |
| 66 | [similar-rattle](https://github.com/jiayaoqijia/similar-rattle) | Listed | jiayaoqijia | That every diff rebuilds both sides is proved. Text cutting, ratios and unified output tested. One algorithm, RawMyers. |
| 67 | [globset-rattle](https://github.com/jiayaoqijia/globset-rattle) | Listed | jiayaoqijia | Matching, each shortcut and the index of a set proved. Reading a glob tested on 30,000 random ones. No GlobMatcher or Windows paths. |
| 68 | [textwrap-rattle](https://github.com/jiayaoqijia/textwrap-rattle) | Listed | jiayaoqijia | Wrapping proved to lose nothing and fit, indent and dedent exact. No Unicode line breaking, optimal fit or hyphenation. |
| 69 | [regex-automata-rattle](https://github.com/jiayaoqijia/regex-automata-rattle) | Listed | jiayaoqijia | The PikeVM, proved to find a match exactly when one exists, none starting earlier, in bounded steps. The parser, the end of a match and groups are tested. |
| 70 | [pulldown-cmark-rattle](https://github.com/jiayaoqijia/pulldown-cmark-rattle) | Listed | jiayaoqijia | CommonMark parsing that always ends, with balanced events and escaped HTML proved. Agreement with the spec is tested. No tables or other extensions yet. |

## Hashes and codes

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 71 | [wyhash-rattle](https://github.com/jiayaoqijia/wyhash-rattle) | Listed | jiayaoqijia | Hash, hasher and random numbers of version 1 proved against the definition. The variant final3 is missing. |
| 72 | [highway-rattle](https://github.com/jiayaoqijia/highway-rattle) | Listed | jiayaoqijia | All three hash sizes, streaming and Hasher proved for every key and message, on AVX2 vectors. No claim about timing. |
| 73 | [ahash-rattle](https://github.com/jiayaoqijia/ahash-rattle) | Listed | jiayaoqijia | The fallback hasher proved for every seed and input. No AES hasher, random seeds, AHashMap or AHashSet. |
| 74 | [qrcode-rattle](https://github.com/jiayaoqijia/qrcode-rattle) | Listed | jiayaoqijia | Reed-Solomon bytes and data bits proved. Version choice, placement, masks and drawing tested. No Micro QR. |
| 75 | [raptorq-rattle](https://github.com/jiayaoqijia/raptorq-rattle) | Listed | jiayaoqijia | Block encoder and decoder proved: an answer is always the source. Whole objects tested. 9 to 18 times slower than the crate. |

## Blockchain

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 76 | [bech32-rattle](https://github.com/jiayaoqijia/bech32-rattle) | Listed | jiayaoqijia | Encoding, decoding, every error and the round trip proved against BIP 173 and BIP 350. No error correction. |
| 77 | [borsh-rattle](https://github.com/jiayaoqijia/borsh-rattle) | Listed | jiayaoqijia | Round trip and a single encoding for each value proved. No derive macros, floats, maps or sets. |
| 78 | [rs_merkle-rattle](https://github.com/jiayaoqijia/rs_merkle-rattle) | Listed | jiayaoqijia | Trees, roots, proofs, multiproofs and rollbacks proved against the definition. That an accepted proof implies membership is not proved. |
| 79 | [bip39-rattle](https://github.com/jiayaoqijia/bip39-rattle) | Listed | jiayaoqijia | Words, checksum, NFKD, seed and the round trip proved. English only. Not constant-time, wipes nothing, and makes no random words. |
| 80 | [bip32-rattle](https://github.com/jiayaoqijia/bip32-rattle) | Listed | jiayaoqijia | Master key, children, paths and texts proved against BIP 32. That public and private children agree is tested. Not constant time. |
| 81 | [alloy-sol-types-rattle](https://github.com/jiayaoqijia/alloy-sol-types-rattle) | Listed | jiayaoqijia | Values, parameters, calls, errors and returns proved, strict reading. No fixed arrays, events, EIP-712 or sol! macro. |
| 82 | [parity-scale-codec-rattle](https://github.com/jiayaoqijia/parity-scale-codec-rattle) | Listed | jiayaoqijia | Round trip and one encoding for each value proved for numbers, compacts, strings, lists, options and tuples. No derives, maps or floats. |
| 83 | [light-poseidon-rattle](https://github.com/jiayaoqijia/light-poseidon-rattle) | Listed | jiayaoqijia | The hash and every error proved for 1 to 12 inputs, against the paper. The constants are taken from the crate, not derived. |
| 84 | [schnorrkel-rattle](https://github.com/jiayaoqijia/schnorrkel-rattle) | Listed | jiayaoqijia | Merlin, Ristretto255, keys, signing and checking proved, and that signatures verify. No batches, derivation or multi-signatures. |

## Systems

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 85 | `linked_list_allocator` | Check first | — | Reviewed 23 Dec: open to anyone who wants to prove code on raw memory by hand. A version over an array could not serve as a global allocator. |
| 86 | [virtio-queue-rattle](https://github.com/jiayaoqijia/virtio-queue-rattle) | Listed | jiayaoqijia | Every function proved against virtio 1.2 for any guest memory. Flat memory only: no atomics, no packed queues. |
| 87 | `write-ahead log` | Check first | — | Reviewed 23 Dec: not claimed. No widely used, maintained crate was found. [rattle-wal](https://github.com/PraxisGrove/rattle-wal) has a log, and `redb` in row 88 covers commits that survive a crash. |
| 88 | [redb-rattle](https://github.com/jiayaoqijia/redb-rattle) | Listed | jiayaoqijia | Tables, write transactions, range reads and commits proved to survive a crash at any point, under a stated model of the disk. Own file format; no savepoints, typed keys or freeing of pages. |
| 89 | [smoltcp-rattle](https://github.com/jiayaoqijia/smoltcp-rattle) | Listed | jiayaoqijia | TCP, UDP and ICMP sockets, buffers and formats proved. The interface tested. No IPv6 there, fragments or congestion control. |
| 90 | [raft-rattle](https://github.com/jiayaoqijia/raft-rattle) | Listed | jiayaoqijia | Elections, log replication and commits of one node proved, with one vote per term. No snapshots or membership changes. Cluster safety is not proved. |

## Additional candidates

| No. | Library | Status | Owner | Progress or starting point |
| ---: | --- | --- | --- | --- |
| 91 | [data-encoding-rattle](https://github.com/jiayaoqijia/data-encoding-rattle) | Listed | jiayaoqijia | Text, bytes, first error and round trip proved for every alphabet of 1 to 6 bits. No line wrapping. 2.6 to 14 times slower. |
| 92 | [base32-rattle](https://github.com/jiayaoqijia/base32-rattle) | Listed | jiayaoqijia | Exact text, bytes and errors proved for all alphabets. The round trip for every input is tested. |
| 93 | [base62-rattle](https://github.com/jiayaoqijia/base62-rattle) | Listed | jiayaoqijia | Encoding, decoding, each error and the round trip proved for both alphabets. No generic arguments or fmt and io writers. |
| 94 | [base16ct-rattle](https://github.com/jiayaoqijia/base16ct-rattle) | Listed | jiayaoqijia | All functions proved, with the exact error for every refused text. Timing is not proved. |
| 95 | [bitstream-io-rattle](https://github.com/jiayaoqijia/bitstream-io-rattle) | Listed | jiayaoqijia | Reading, writing, every error and the round trip proved in both bit orders. No signed values or generic streams. Slow. |
| 96 | [smallstr-rattle](https://github.com/jiayaoqijia/smallstr-rattle) | Listed | jiayaoqijia | Every method proved with the contracts of String, always valid UTF-8. No drain, retain or range indexing. |
| 97 | [itertools-rattle](https://github.com/jiayaoqijia/itertools-rattle) | Listed | jiayaoqijia | Twenty-three of the most used adaptors proved for every source and item type. Most other methods, such as permutations, are missing. |
| 98 | [rand_pcg-rattle](https://github.com/jiayaoqijia/rand_pcg-rattle) | Listed | jiayaoqijia | All four generators, seeding and jumps proved against the PCG definition. Not for secrets. |
| 99 | [pathdiff-rattle](https://github.com/jiayaoqijia/pathdiff-rattle) | Listed | jiayaoqijia | diff_paths proved for every two paths, also when there is no answer. Linux paths only. |
| 100 | [unicode_categories-rattle](https://github.com/jiayaoqijia/unicode_categories-rattle) | Listed | jiayaoqijia | All 35 questions of the crate proved for every character, on its Unicode 9 data. |
