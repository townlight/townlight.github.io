# Townlight Windows Department Workflows

**Edition:** Townlight for Windows 1.12.0.1 public beta.

**Windows 1.12.0.1:** the workflows in this guide have the same features in the current release. Utilities, Library, and Elections records, their handoffs to other products, and staff sign-in sessions are now kept in the city's PostgreSQL database. See the [1.12.0.1 acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.12.0.1/ACCEPTANCE-Windows-1.12.0.1.md).

[Signed Windows MSI](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.12.0.1/Townlight-Windows-x64-1.12.0.1.msi) · [Windows release catalog](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.12.0.1) · [Installed acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.12.0.1/ACCEPTANCE-Windows-1.12.0.1.md)

## Before using the workflows

Install the signed Windows MSI and finish the [Suite first-run steps](https://townlight.github.io/manuals/suite.html#first-run) on a test profile. Confirm the necessary staff access on the authoritative host. Configure a compatible city-facing portal and SMTP before evaluating resident delivery. Use synthetic cases to practice the procedures.

## Workspaces and connected records

| Workspace | Staff decision | Readback |
|---|---|---|
| [Utilities](https://townlight.github.io/manuals/utility.html) | Select an approved city policy version and approve a reply on the original 311 case. | On the same tracker verify approved text, citation and matching notification. On retry keep the existing case and durable key. |
| [Library](https://townlight.github.io/manuals/library.html) | Review a saved program revision, approve it as authorized administrator and review it again in Communications before scheduling. | Verify the published article, SMTP receipt, Records archive and source-to-article link. |
| [Elections](https://townlight.github.io/manuals/elections.html) | A separate designated election official approves the exact cited revision. Communications reviews it before publishing or correcting. | Keep the correction on the same article URL and verify both archived versions independently. |

## Administration, privacy and recovery

- Give approved staff the named module roles they need. Elections administrators designate eligible active staff. The designated official must be someone other than the author of the revision they approve.
- Keep internal notes in staff-only fields. Review public text and citations before approving. Verify the public page and archive after delivery.
- Use the existing host backup for full data and configuration, including the PostgreSQL database and associated 311, Communications and Records data. Stop writers before copying data through the host-supported workflow.
- After restart or restore, reopen original IDs. Check case workpapers and publication revisions, then read the exact Records attachments and compare their identities to expected receipts.

## Evidence and supported evaluation

Historical Windows 1.11.0.1 evidence: hosted fresh Windows testing verified Utilities, Library and Elections workflows and recovery on the signed Windows 1.11.0.1 build. A follow-up on two physical Windows PCs passed Utilities, Library publication after desktop exit and readback after reopening, and Elections publication and correction. It also verified backup and restore and read the restored records from the workstation. A hosted run verified the signed upgrade from 1.10.0.1, including Elections, and uninstall preserved the tracked city data and configuration. See the [two-PC acceptance report](https://github.com/townlight/townlight/blob/main/release/ACCEPTANCE-Windows-1.11.0.1-two-pc.md) and the [hosted upgrade and uninstall results](https://github.com/townlight/townlight/blob/main/release/ACCEPTANCE-Windows-1.11.0.1-hosted-upgrade.md). The release acceptance identifies evidence and limits for the exact installer.

## Integration references

[311 tracker guide](https://townlight.github.io/manuals/311.html) · [Communications publishing](https://townlight.github.io/manuals/communications.html) · [Records archives](https://townlight.github.io/manuals/records.html) · [Resident portal](https://townlight.github.io/manuals/portal.html) · [Staff access](https://townlight.github.io/manuals/windows-staff-workflows.html) · [Release source and API reference](https://townlight.github.io/reference/index.html#release-11201)
