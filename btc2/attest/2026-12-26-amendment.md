# Amendment manifest, 2026-12-26

**BTC-2** · record inception 2026-12-18.

This manifest records an amendment to the Disclosure, section 1, and to the repository guide, as
entered in the changelog. Its SHA-256 hash is anchored on the Bitcoin blockchain with OpenTimestamps;
the proof is the `.ots` file of the same name. The amendment takes effect once the proof is made.
This file is not edited.

## 1. Documents fixed by this manifest

| Item | File | SHA-256 |
|---|---|---|
| public | `btc2/DISCLOSURE.md` | `4e3436f6b43e737db0bc2a4e219b1da26d7fe51fee6a607fbf598d70c3007eb5` |
| public | `README.md` | `073e5747a4fde2587ff098a895c50299c18d6681b44721a76032d16d20b0ca0d` |
| public | `btc2/CHANGELOG.md` | `efcb4f0e599a725fb1f2455977a5627ffb3a0e59b27be78771c406b82b4be6f8` |

## 2. The amendment

- BTC-1, a separate program with a record of its own, is retired from 31 December 2026 in favour of
  BTC-2. It opens no new positions after 23:40 UTC that day, and the positions it still holds close
  under its own rules.
- Nothing about BTC-2 changes. Its rules, its account and its record continue as before.
- The repository guide no longer describes a naming rule for programs that allocate among other
  managers.
- No threshold of the Risk Limits or term of the Methodology changes, and no published figure is
  affected.

## 3. Verification

```
ots verify 2026-12-26-amendment.md.ots
sha256sum DISCLOSURE.md CHANGELOG.md ../README.md    # inside btc2/; compare with section 1
```
