# Amendment manifest, 2026-12-26

**BTC-1** · record inception 2026-10-01.

This manifest records an amendment to the Disclosure, section 1, and to the repository guide, as
entered in the changelog. Its SHA-256 hash is anchored on the Bitcoin blockchain with OpenTimestamps;
the proof is the `.ots` file of the same name. The amendment takes effect once the proof is made.
This file is not edited.

## 1. Documents fixed by this manifest

| Item | File | SHA-256 |
|---|---|---|
| public | `DISCLOSURE.md` | `042e899d4404c16ea3a77896aa4b67378543254d087709bf4fe7830895e6f24c` |
| public | `README.md` | `073e5747a4fde2587ff098a895c50299c18d6681b44721a76032d16d20b0ca0d` |
| public | `CHANGELOG.md` | `2edf1986459191b57dfd98598ab6dcca5a265b4cca84eceb7aff49b6ce48a36f` |

## 2. The amendment

- From 31 December 2026 the Program is retired in favour of BTC-2. It opens no new positions after
  23:40 UTC that day.
- Positions still open then are closed by the Program's own rules, not early. The record ends at the
  first Valuation Point at which the Account holds no position, and that month's Monthly Report is
  the last.
- The repository guide no longer describes a naming rule for programs that allocate among other
  managers.
- No threshold of the Risk Limits or term of the Methodology changes, and no published figure is
  affected.

## 3. Verification

```
ots verify 2026-12-26-amendment.md.ots
sha256sum DISCLOSURE.md README.md CHANGELOG.md    # compare with section 1
```
