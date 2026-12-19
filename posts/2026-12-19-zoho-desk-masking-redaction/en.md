For Directors & IT Managers · Trading & FMCG

# Card and bank details in support tickets: masking and redaction in Zoho Desk

Customers often send account numbers, card photos or personal data through tickets. Zoho Desk now lets you protect it without deleting the ticket. [See how it works](#solusi)

## The problem: sensitive data lingers in ticket history

Picture an FMCG distributor or trading company with dozens of support staff. A customer reports a wrong transaction and pastes an account or card number into the ticket. Billing needs it; other agents in the department do not. If it stays readable across every thread, the exposure lasts as long as the ticket is stored.

## The solution: mask to hide, redact to erase

Zoho documents two mechanisms, enabled per department:

|  | Masking | Redaction
| Purpose | Limits who can see data still needed | Removes data that must no longer be kept
| Data | Stays stored, hidden in the ticket and API responses | Permanently erased
| Later access | Permitted users can unmask temporarily; it is masked again on refresh or reopen | Cannot be viewed or restored

The ticket and the rest of the conversation remain. Masked data also stays hidden in quoted replies and forwards, so it is not shared by accident. Every action (mask, view, unmask, redact) is recorded in the audit log with who and when.Illustration of a ticket: masked (hatched) and redacted (black) fields. An STT-made example, not a Zoho screenshot and not client data.

## The workflow we suggestA process illustration, not client data. Based on scenarios in Zoho documentation.

## Getting started

- An admin, or a user with Manage Privacy Settings, opens Setup > Security and Privacy > Masking and Redaction.
- Enable Content Masking and Content Redaction separately for the relevant departments, for example billing and customer support.
- Set profile permissions for who can mask, view and redact.
- Agree internal rules on when to mask and when to redact (for example after a refund completes).
- Review the audit log regularly.

## Data security and limits

Because masking and redaction are manual, staff discipline matters. Masking also applies only to occurrences within the same thread or comment, not the whole ticket. For AI, Zoho's release notes also list PII Protection, which masks personal data before it reaches GenAI models and AI agents; that is separate from this manual masking.

## Sources

-  [Zoho Desk release notes (Nov 2026)](https://www.zoho.com/desk/release-notes.html)
-  [Zoho Help: Understanding manual content masking and redaction in Zoho Desk](https://help.zoho.com/portal/en/kb/desk/data-administration/security-settings/articles/understanding-manual-content-masking-and-redaction-in-zoho-desk)

Features and availability follow official Zoho documentation as of the publish date and may change. Check your edition and data center before implementing. Zoho and STT are separate entities; no STT client results are claimed in this article.

## Frequently asked questionsDoes Zoho Desk detect sensitive data automatically?

Not for this feature. Zoho documents masking and redaction as manual actions; sensitive data is not detected automatically.Which editions include it?

Zoho release notes mark it Professional edition onwards, configured per department.Can redacted data be recovered?

No. Redaction erases it permanently from Zoho Desk, unlike masking, which only hides it.Does this replace compliance with Indonesia's Personal Data Protection law?

No. It is an operational tool. Retention policy and the legal basis for processing remain the company's call, with legal counsel.

## Free consultation for your support team

Tell us about your support process. We help map what can be tidied up with Zoho Desk. [Book a free consultation](https://solusindotama.com/#contact)

marketing@sttindo.com

PT Solusindo Total Teknikatama · Zoho Authorized Partner
The City Tower Level 12, Jl. MH Thamrin No. 81, Jakarta 10310 ·  [+62 21 294 91975](tel:+622129491975)  ·  [marketing@sttindo.com](mailto:marketing@sttindo.com)

[About](../../about.html?lang=en)  ·  [Contact](../../contact.html?lang=en)  ·  [Privacy Policy](../../privacy.html?lang=en)  ·  [Terms of Use](../../terms.html?lang=en)  [Chat WhatsApp](https://wa.me/6287815055127?text=Halo%2C%20saya%20tertarik%20dengan%20layanan%20Solusindo.%20Bisa%20bantu%20saya%3F)
