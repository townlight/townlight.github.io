# Townlight Utilities User Manual

**Edition:** Townlight for Windows 1.11.0.1 public beta.

[Signed Windows MSI](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.11.0.1/Townlight-Windows-x64-1.11.0.1.msi) · [Windows release catalog](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.11.0.1) · [Installed acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.11.0.1/ACCEPTANCE-Windows-1.11.0.1.md)

## Staff workflow

1. Sign in using the city’s authorized staff account. Open the original 311 request that asks about payment options. Keep that case ID so the resident’s existing link and history stay intact.
2. Select the exact approved city policy version. If the correct policy has not been registered, ask an administrator to register it before preparing a reply.
3. Save the draft and any internal notes. Review the public text and citation before approving the reply. Only the public text and policy citation belong in the resident response.
4. Reopen the original request and check its public thread, approved revision, notification and durable reply information. The resident receives the matching notification under the city’s configured SMTP settings.

## Administrator and support tasks

- Register approved public policy with its identifier and version before it is offered to staff. Verify that the version the clerk selects has the correct municipal source.
- Keep the Utilities module limited to authorized staff. Configure the 311 resident tracker and SMTP separately for a testing or production environment.
- For a pending approved reply, reopen the original case and retry with its existing stable key. Check the resident thread and notification record before creating any new work. Use the same case across application restart.
- Use the authorized host backup and restore workflow for the profile and its Data/config directories. Confirm availability after recovery by reopening the original case and verifying the policy version and citation.

## Workflow boundary

This workflow covers staff review of responses to existing 311 requests. Billing, payment processing, account changes, shutoff and reconnect decisions remain in the relevant city systems.

[311 user manual](https://townlight.github.io/manuals/311.html) · [Utilities source documentation](https://github.com/townlight/utility/blob/main/USER-MANUAL.md)

## Related guides

[Combined department operating guide](https://townlight.github.io/manuals/windows-utilities-library-elections.html) · [Suite manual](https://townlight.github.io/manuals/suite.html) · [First run](https://townlight.github.io/manuals/suite.html#first-run) · [Help and feedback](https://townlight.github.io/support.html)
