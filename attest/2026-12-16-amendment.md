# Amendment manifest, 2026-12-16

**BTC-1** · record inception 2026-10-01.

This manifest records an amendment to the Disclosure, section 1, and a correction to the
introduction of the version register, as entered in the changelog. Its SHA-256 hash is anchored on
the Bitcoin blockchain with OpenTimestamps; the proof is the `.ots` file of the same name. The
amendment takes effect once the proof is made. This file is not edited.

## 1. Documents fixed by this manifest

| Item | File | SHA-256 |
|---|---|---|
| public | `DISCLOSURE.md` | `634d2c98bf62b132fdf30a088494e97a7fd7727b72b32a4a4755521d683b3f79` |
| public | `attest/versions.md` | `e4cb650d894c9f83b14547c340844b822b70796daac3ec70be3ff7dcb14d8523` |
| public | `CHANGELOG.md` | `0e0075a2e45ebe3f5928c53325b6bfcc1dff14983f101f446629fdeb5e94260b` |

## 2. The amendment

- Disclosure, section 1: since 16 December 2026 the operator has also traded BTC-2, a separate
  program, in a separate account. Some of BTC-2's signals come from BTC-1's own model, under
  different trading rules, and the two may hold similar positions at the same time. BTC-2 is not
  part of this record and will have a record of its own. The statement about other accounts now
  excepts BTC-2.
- BTC-2 began trading before this amendment was made. From 16 December 2026 until the amendment
  took effect, the Disclosure did not disclose BTC-2.
- Version register: a change of Program is not a version and closes the record, as the Methodology,
  section 7, already provides.
- BTC-1's account, version and trading rules are unchanged. Nothing in the Methodology or the Risk
  Limits changes, and no published figure is affected.

## 3. Verification

```
ots verify 2026-12-16-amendment.md.ots
sha256sum DISCLOSURE.md attest/versions.md CHANGELOG.md    # compare with section 1
```
