# Work with ClearGlass

Page copy for clearglassinc.com/work-with-clearglass (and the "Work with ClearGlass" section linked from every flagship README). Replace bracketed values. Remove any offer you cannot deliver this quarter.

---

## Security and automation you can verify

ClearGlass builds and reviews security systems for teams that need evidence, not slides. Our open-source tools are public, tested and documented with their limits. Our engagements follow the same rule: every finding has a source, every recommendation has a reason, and nothing changes in your environment without your approval.

### Engagements

**1. Security architecture review** [CONFIRM offer and price]
For teams shipping agentic or automated systems. We map trust boundaries, approval points and audit evidence, and return a prioritized findings report with the exact control for each.
Typical length: [2-3 weeks]. Fixed fee: [PRICE or "on request"].

**2. Governed AI workflow automation** [CONFIRM]
We automate a business workflow end to end with human approval gates, hash-chained records and a kill switch, built on patterns from [ClearGlass Active Defense](https://github.com/<OWNER>/clearglass-active-defense).
Typical length: [4-6 weeks].

**3. AI agent and plugin supply-chain review** [CONFIRM]
We inventory the agents, plugins and integrations your teams use, rank them by provenance and reach, and give you an approval policy. Built on [ClearGlass Plugin Watch](https://github.com/<OWNER>/clearglass-plugin-watch).
Typical length: [1-2 weeks].

### How we work

- Written scope and authorization before any work starts.
- Least access: read-only first; write access only for agreed changes.
- Your data stays in your environment unless the contract says otherwise.
- Every deliverable lists what was verified and what was not.

### Proof

- Open-source code: [github.com/<OWNER>](https://github.com/<OWNER>)
- Case studies: [link, only once a client has approved one]

### Start

Book a 30-minute discovery call: [BOOKING LINK]
Or email [BUSINESS EMAIL] with your team size, the system in question and your timeline.

CLEARGLASS: See Through Everything.

---

## Structured data for this page

Paste into the page `<head>`. Keep `name`, `url` and `sameAs` identical on every page and in the GitHub profile.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.clearglassinc.com/#org",
      "name": "ClearGlass Inc.",
      "url": "https://www.clearglassinc.com/",
      "slogan": "See Through Everything",
      "founder": { "@id": "https://www.clearglassinc.com/#founder" },
      "address": { "@type": "PostalAddress", "addressLocality": "[CITY]", "addressRegion": "[PROVINCE OR STATE]", "addressCountry": "[CA or US]" },
      "sameAs": [
        "https://github.com/<OWNER>",
        "https://www.linkedin.com/company/[VERIFIED SLUG]"
      ]
    },
    {
      "@type": "Person",
      "@id": "https://www.clearglassinc.com/#founder",
      "name": "[YOUR NAME]",
      "jobTitle": "[ONE TITLE]",
      "worksFor": { "@id": "https://www.clearglassinc.com/#org" },
      "sameAs": [
        "https://github.com/ClearGla88",
        "https://www.linkedin.com/in/[VERIFIED SLUG]"
      ]
    },
    {
      "@type": "SoftwareSourceCode",
      "name": "ClearShield",
      "description": "Local, defensive monitoring for Linux hosts: file integrity, TCP listeners, SSH authentication failures, HMAC-chained audit log.",
      "codeRepository": "https://github.com/<OWNER>/clearshield",
      "programmingLanguage": "Python",
      "license": "[LICENCE URL]",
      "author": { "@id": "https://www.clearglassinc.com/#org" }
    },
    {
      "@type": "Service",
      "name": "Security architecture review",
      "provider": { "@id": "https://www.clearglassinc.com/#org" },
      "areaServed": "[REGION]"
    }
  ]
}
</script>
```
