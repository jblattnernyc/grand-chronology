# Version G implementation verification

[Package guide and source locations](README.md)

**Grand Chronology · Package revision 1.5 · December 11, 2026**  
Prepared for John Blattner

## Finding

All three settings matched [Version G](ChatGPT%20Custom%20Instructions%20-%20Version%20G%20-%202026-12-11.txt). ChatGPT displayed the adopted wording in Chrome. Runner and Draft Runner each stored it independently in custom mode. No correction was needed.

John Blattner adopted P10 verbatim on December 11, 2026, declined P12 and waived Stage 2 experimentation. After reporting that he had updated all three settings, he requested read-only verification. The checks did not change settings or generate test responses.

## Evidence by application

| Application | Evidence inspected | Result |
|---|---|---|
| ChatGPT web in Google Chrome | Live Custom Instructions field in Personalization | The complete accessible field value matched all 860 characters, including punctuation. Save was disabled at inspection. |
| Grand Chronology Runner | `~/.grand_chronology_state.json` | `custom_instructions_mode` was `CUSTOM`. The saved text matched G byte for byte. |
| Grand Chronology Draft Runner | `~/.grand_chronology_draft_runner_state.json` | `custom_instructions_mode` was `CUSTOM`. The saved text matched G byte for byte. |

The browser comparison covers the displayed value at inspection. It did not include a reload, a server-side check or a cryptographic digest of the browser field. The desktop checks establish the contents of the two saved files. They do not independently establish what each open window displayed or what a future prompt will contain.

## Reference and comparison method

The adopted file contains 860 characters, 122 whitespace-separated words and 10 sentences. Its bytes match P10 in the December 11 conversation at [line 254](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md#L254), [line 301](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md#L301) and [line 437](20261211-1508-ChatGPT-Compare%20Custom%20Instructions%21.md#L437), excluding the source line endings.

For each application, the comparison decoded the JSON string in `custom_instructions_text` and encoded that value as UTF-8 without trimming or normalization. The reference file and both extracted values share this SHA-256 digest. It applies only to the instruction text.

`d5218491843468a1b84fdd3ccb24ea8b5756407ca38491bfd17cd1228f374c5f`

## Historical interpretation

The [December 11 discussion](December%2011%20Conversation%20-%20P10%20and%20P12%20-%202026-12-11.md) records F as the original setting and P10 as the recommendation. The later owner decision and settings checks establish adoption and configuration. The exact activation time remains unknown.

F remains the last wording in the [187 reviewed records](Evidence%20register.md). None documents G. A first archived use date requires a session record containing the actual wording in Prompt #35. The settings check adds no session to the register and supplies no evidence of a change in response quality. No experiment or future session is needed to complete this verification.

[Version catalog](ChatGPT%20Custom%20Instructions%20-%20Version%20Catalog%20-%202026-12-11.md) · [Comparative analysis](Custom%20Instructions%20-%20Comparative%20Analysis%20-%202026-12-11.md) · [Adoption and interpretation](Version%20G%20-%20Adoption%20and%20Interpretation%20-%202026-12-11.md)
