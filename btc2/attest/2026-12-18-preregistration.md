# Pre-registration manifest, 2026-12-18

**BTC-2** · account inception 2026-12-16 · record inception 2026-12-18 · own capital.

**Record inception: the end of 2026-12-18 UTC**, the first valuation point of the record. The
period from account inception to record inception is the pilot, which is not part of the record
(Disclosure, section 1).

This manifest records, before record inception, the documents that define the strategy's
scope, the method of measurement and the review thresholds. Its
SHA-256 hash is anchored on the Bitcoin blockchain with OpenTimestamps; the proof is the `.ots` file
of the same name. Any later change to an item listed here is made by issuing a new, dated and
anchored manifest. This file is not edited.

## 1. Documents fixed by this manifest

| Item | File | SHA-256 |
|---|---|---|
| public | `README.md` | `a254548beb8b171e31af5a998ca6110e3361b0748f915586b766e49851fcfe7f` |
| public | `btc2/METHODOLOGY.md` | `5d378fb713ea4b6f13e4709c8161b3588a9f025cb3d2143b7a84317b46e3dae9` |
| public | `btc2/DISCLOSURE.md` | `53e8057ac78e55d22d5a2d9f5e7d0be36b0859465965b025e0492f40771f5a7e` |
| public | `btc2/RISK_LIMITS.md` | `fc62085799799029ea5dcdec4c2314efdf82e32eb4cf66eac2c87bbe36a7dd6e` |
| public | `btc2/CHANGELOG.md` | `c284933f039fc77924192624fde1daafca61034606f6463f0bf82f19f9fd8550` |
| public | `btc2/attest/accounts.md` | `c3ffc5a8fd1e61b4575e55ffdf01b015a53d92082fc33903e35cf24903efb769` |
| public | `btc2/attest/versions.md` | `750c39e00089de571b023ade0f888032d6338735145b8684fc342c831c428e33` |
| sealed | `2026-12-18-btc2-preregistration.sealed.md` (deployed parameters, model checksums and the hashes of internal documents; not public, available to verifiers under NDA) | `b60b2cfdb99276a2933e71c9b7de591c922d98760f852d853b2296460a9fb0ae` |
| internal (hash only) | internal risk policy | `a1647682bb8670037e92dcd75cae99162b8f9920e34d8f4da4af7d673eb15325` |
| internal (hash only) | deployed configuration | `fd462623db9afe06f2a0cb0e3b485d0c306355455191d2c12a12d3fcc7e9b543` |
| internal (hash only) | model file checksums, first list | `4b265384c0ddb34d56076f991271be92d9722067459e12dc76b1bc4f9cc3d488` |
| internal (hash only) | model file checksums, second list | `7f22c25602ed4a65f9413823db972b6c9aaac1f6ea082d773e0bf4d516dcad05` |
| internal (hash only) | live entry point | `2dfc3f9188c9133b08038d5e7490a85ba655cc5015cf7629468f1cdff1ecd587` |

## 2. Internal files

- Deployed configuration: the complete configuration of the deployed strategy and the procedure
  for reproducing its backtest. Fixed here so that the deployed configuration is not open to later
  revision.
- Internal risk policy: the unabridged document of which the public Risk Limits are the excerpt.
- Model file checksums: the hashes of the deployed model files, in two lists. If a hash
  differs, the live process either does not start or opens no new positions from the model concerned.
- Live entry point: the source file whose deployed parameter line is reproduced verbatim in the
  sealed manifest.

## 3. Account

One USDT-margined futures account, listed in the account register, funded with reout's proprietary
capital, account inception 2026-12-16 01:40:33 UTC. It is separate from the account of BTC-1. The
account identifier and the size of the account are available under NDA. Roster and transition procedure: the account register and the Methodology, section 7.

## 4. Verification

```
ots verify 2026-12-18-preregistration.md.ots
sha256sum METHODOLOGY.md DISCLOSURE.md RISK_LIMITS.md    # compare with section 1
```

The `.ots` proof for the sealed manifest is also published. It establishes that the sealed file
existed at this date without disclosing its contents.
