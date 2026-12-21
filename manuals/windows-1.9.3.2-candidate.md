# Townlight Windows 1.9.3.2 release notes

> **Historical release.** This page describes Windows 1.9.3.2. The current release is Windows 1.13.0.1. See the [current release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.1).

Windows 1.9.3.2 was a signed public beta, published 2026-11-24T05:50:39Z. The signed MSI passed direct-upgrade, lifecycle, and fresh exact-artifact acceptance checks.

This release included private managed Records attachment downloads for authorized staff, with byte-count and SHA-256 verification before the workstation copy is saved, and a Station fix for an operator-control race during session renewal and polling.

Physical component checks used synthetic test data. A private Records attachment of 2,174,280,536 bytes with SHA-256 `d7285a6c7d5fdc647ce8aada943e6a668ca63a1e5137db07b673250fa8bff775` was downloaded; the saved copy matched the expected size and hash, and audio and video decoded near the end. In a separate short physical Station check, four operator polls succeeded during a delayed renewal response, Stop returned HTTP 202, and the recording completed normally.

These physical checks are component evidence. The signed MSI passed direct-upgrade, lifecycle, and fresh exact-artifact acceptance checks. A fixture-only correction was made without rebuilding the signed MSI.

## Published release links

- Signed MSI: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/Townlight-Windows-x64-1.9.3.2.msi>
- Release catalog: <https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.3.2>
- Checksums: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/SHA256SUMS-Windows-1.9.3.2.txt>
- Acceptance: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/ACCEPTANCE-Windows-1.9.3.2.md>
- Maintainer handoff: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/HANDOFF-Windows-1.9.3.2.md>
- Signing evidence: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/Signing-Evidence-Windows-1.9.3.2.txt>
- Corresponding source: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/Townlight-Windows-1.9.3.2-Corresponding-Source.zip>
- Installed evidence: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/Townlight-Windows-1.9.3.2-Installed-Evidence.zip>
- Signing receipt: <https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.3.2/Townlight-Windows-1.9.3.2-signing-receipt.json>

Verified signed MSI metadata: Suite source `67d56f24c12be4f2a409d1940ca4199a226adcfc`; MSI SHA-256 `b00510e0649552b5efd9744513bf9fcaf59cbee5755fd864eb922a5151c96b77`; size 1,866,072,064 bytes; published 2026-11-24T05:50:39Z.
