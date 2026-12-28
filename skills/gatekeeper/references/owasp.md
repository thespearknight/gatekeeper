# OWASP map

OWASP publishes widely used lists of security risks. The tables below show which checks cover each risk. The numbers on the right are the check numbers in `checklist.md`.

Mapped on 27 December 2026. OWASP updates these lists, so check owasp.org for a newer edition.

## OWASP Top 10:2025

| Risk | Name | Check |
| --- | --- | --- |
| A01 | Broken Access Control | 1, 2, 3, 9, 14, 46, 76, 77 |
| A02 | Security Misconfiguration | 7, 10, 18, 21, 49, 83 |
| A03 | Software Supply Chain Failures | 15, 24, 84 |
| A04 | Cryptographic Failures | 8, 43, 48 |
| A05 | Injection | 5, 6, 78 |
| A06 | Insecure Design | 28, 29, 31, 50, 80 |
| A07 | Authentication Failures | 4, 21, 22, 43, 45, 54, 81 |
| A08 | Software or Data Integrity Failures | 19, 24, 78, 84 |
| A09 | Security Logging and Alerting Failures | 12, 36, 39 |
| A10 | Mishandling of Exceptional Conditions | 25, 62, 73 |

## OWASP API Security Top 10 2023

| Risk | Name | Check |
| --- | --- | --- |
| API1 | Broken Object Level Authorization | 9 |
| API2 | Broken Authentication | 2, 22, 45, 81 |
| API3 | Broken Object Property Level Authorization | 77, 79 |
| API4 | Unrestricted Resource Consumption | 4, 30, 71, 82 |
| API5 | Broken Function Level Authorization | 14, 46 |
| API6 | Unrestricted Access to Sensitive Business Flows | 11, 31, 80 |
| API7 | Server Side Request Forgery | 76 |
| API8 | Security Misconfiguration | 7, 8, 10, 18 |
| API9 | Improper Inventory Management | 83 |
| API10 | Unsafe Consumption of APIs | 85 |

## OWASP Top 10 for LLM Applications 2026

| Risk | Name | Check |
| --- | --- | --- |
| LLM01 | Prompt injection | 32 |
| LLM02 | Sensitive information disclosure | 33, 79 |
| LLM03 | Excessive agency | 27, 32 |
| LLM04 | Supply chain | 15, 24, 84 |
| LLM05 | Data and model poisoning | 86 |
| LLM06 | Unbounded consumption | 4, 30, 82 |
| LLM07 | Misinformation | 34 |
| LLM08 | Hidden context exposure | 86 |
| LLM09 | Vector and embedding weaknesses | 86 |
| LLM10 | Improper output handling | 85 |

Each row means that at least one check looks at that risk. OWASP has not reviewed or approved this skill.
