# Notion Mail Security & Account Email FAQs

## Question
How do I change my Notion account email?

## Article Title
Notion Mail security practices

## Summary
Learn about how we handle security for Notion Mail ✉️

---

## Contents
1. General questions
2. Data and security

---

# General Questions

### What email providers does Notion Mail support?
Notion Mail currently only supports Gmail. Microsoft Outlook is not supported at this time.

### Is Notion Mail compatible with SSO and SCIM protocols?
Yes, Notion Mail offers full compatibility with SSO (Single Sign-On) and SCIM protocols, ensuring seamless integration with your authentication and user provisioning systems.

### Does Notion Mail integrate with Notion’s analytics and audit log?
Not at this time. However, administrators can monitor user activity and retrieve audit logs through the Google Admin Console.

### Can administrators control member access to Notion Mail?
Yes. Admins can approve or deny access via:
- Notion Admin Console → People → Toggle 'Enable Notion Mail'
- Google Admin Console (workspace level)

### Can administrators opt out of Notion Mail’s AI features?
Yes. On the Enterprise Plan with verified domain:
- Go to Settings in Notion
- Toggle off Notion AI
(You must verify your domain first.)

---

# Data and Security

### What encryption does Notion Mail use?
- AES-256 for data at rest
- TLS 1.2+ for data in transit
- Encryption covers internal networks, Cloud storage, databases, and backups

### What data types are collected?
- Email metadata (labels, dates, addresses)
- Email content (body, snippets, subject lines)
- Quick replies
- User settings (signature, display name, profile pic)

### What permissions are required from Gmail?
- /auth/userinfo.email
- /auth/userinfo.profile
- /auth/calendar
- /auth/contacts.readonly
- /auth/contacts.other.readonly
- /auth/directory.readonly
- https://mail.google.com/

### How do users authenticate?
- Same sign-in method as Notion (SAML supported)
- Gmail OAuth 2.0 used to access mail
- Admins can restrict access by domain

### Cloud Hosting Details
- Hosted on AWS (us-west-2 region)

### Does Notion Mail have a bug bounty?
Yes. See Responsible Disclosure Policy.

### Data deletion
- Email moved to Trash in Notion = Gmail Trash
- Email not restored will be permanently deleted

### Can I uninstall Notion Mail?
Yes. Go to Settings → Delete Mail data

### Remote image loading
Images are securely proxied to prevent IP tracking.

### Tracker blocking
- IP and geo-tracking blocked
- Read receipt blocking coming soon

### AI training
- Customer Data is NOT used to train models
- Zero retention for Enterprise plans

### GDPR Data Processing Agreement
Notion Mail follows Notion's DPA.

### Subprocessors
See list of third-party subprocessors here → [URL]

### Compliance
- SOC 2 Type I (Type II in progress)
- HIPAA (with configuration)
- ISO 27001:2022 by end of 2025

---

# Retention Policies

### Does Notion Mail support zero retention?
Yes, for Enterprise users.

### Non-Enterprise Plan retention
LLM providers retain Customer Data ≤ 30 days before deletion.

### Embeddings
Powered by OpenAI’s embedding API. No customer data retained.

