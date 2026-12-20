import hashlib
import re
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import gc_verifier


TOPIC = "the Big Bang"
SYNTHETIC_CONVERSATION_ID = "11111111-2222-4333-8444-555555555555"
OTHER_SYNTHETIC_CONVERSATION_ID = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
TIMESTAMP_LINE = (
    "TIMESTAMP: Monday, June 29th, 2026 at 11:49:03 EDT (-04:00) - "
    "RFC 2822: Mon, 29 Jun 2026 11:49:03 -0400 - "
    "ISO 8601: 2026-06-29T15:49:03Z - UNIX TIMESTAMP: 1782748143 - "
    "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
    "Could you please provide a summary of this conversation?"
)


def canonical_prompt(index):
    return gc_verifier.CANON_STEMS[index - 1].replace(" x", f" {TOPIC}")


def build_messages(prompt_35):
    messages = []
    for index in range(1, 35):
        messages.append({"role": "user", "content": canonical_prompt(index)})
        messages.append(
            {
                "role": "assistant",
                "content": f"Response {index} explains {TOPIC} in a complete sentence for verification.",
            }
        )
    messages.append({"role": "user", "content": prompt_35})
    messages.append(
        {
            "role": "assistant",
            "content": "This is the final summary response for the completed verification test transcript.",
        }
    )
    return messages


def build_markdown(messages, heading_level=2):
    parts = ["# Test Transcript"]
    heading = "#" * heading_level
    for message in messages:
        role = message["role"].upper()
        parts.extend([f"{heading} {role}", message["content"]])
    return "\n\n".join(parts).rstrip() + "\n"


def build_mark_zhao(messages):
    parts = [
        "# Synthetic Grand Chronology Session",
        "**User:** Test Researcher  ",
        "**Created:** 7/31/2026 09:00:00  ",
        "**Updated:** 7/31/2026 10:00:00  ",
        "**Exported:** 7/31/2026 10:05:00  ",
        "**Link:** [https://chatgpt.com/c/11111111-2222-4333-8444-555555555555]"
        "(https://chatgpt.com/c/11111111-2222-4333-8444-555555555555)  ",
    ]
    for index, message in enumerate(messages, 1):
        heading = "## Prompt:" if message["role"] == "user" else "## Response:"
        parts.extend([heading, f"7/31/2026, 9:{index % 60:02d}:00 AM", message["content"]])
    parts.extend(["---", "Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)"])
    return "\n\n".join(parts).rstrip() + "\n"


def build_chatgpt_prompt_35():
    return f"""[THE BIG BANG]

AI-GENERATED TITLE: "The Big Bang"

CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}

ASSISTANT: ChatGPT (GPT-5.5)

DEVELOPER: OpenAI

USER: John Blattner

{TIMESTAMP_LINE}
"""


class Prompt35MetadataProfileTests(unittest.TestCase):
    def test_explicit_local_ollama_profile_is_recorded(self):
        prompt_35 = f"""[THE BIG BANG]

SESSION PROFILE: LOCAL_OLLAMA

ASSISTANT: gpt-oss:20b via Ollama

DEVELOPER: OpenAI

USER: John Blattner

LOCAL RUNTIME
RUNTIME: Ollama
LOCAL API ENDPOINT: http://localhost:11434/api
MODEL: gpt-oss:20b

{TIMESTAMP_LINE}
"""
        report = gc_verifier.analyze_messages(build_messages(prompt_35))

        self.assertTrue(report.pass_status)
        self.assertEqual(report.meta_35["metadata_profile"], "local_ollama")
        self.assertEqual(report.meta_35["metadata_profile_source"], "explicit")

    def test_local_ollama_prompt_35_can_omit_ai_generated_title(self):
        prompt_35 = f"""[THE BIG BANG]

ASSISTANT: gpt-oss:20b via Ollama

DEVELOPER: OpenAI

USER: John Blattner

LOCAL RUNTIME
RUNTIME: Ollama
LOCAL API ENDPOINT: http://localhost:11434/api
MODEL: gpt-oss:20b

{TIMESTAMP_LINE}
"""
        report = gc_verifier.analyze_messages(build_messages(prompt_35))

        self.assertTrue(report.pass_status)
        self.assertEqual(report.meta_35["metadata_profile"], "local_ollama")
        self.assertIsNone(report.meta_35["ai_generated_title"])

    def test_chatgpt_prompt_35_still_requires_ai_generated_title(self):
        prompt_35 = f"""[THE BIG BANG]

ASSISTANT: ChatGPT (GPT-5.5)

DEVELOPER: OpenAI

USER: John Blattner

{TIMESTAMP_LINE}
"""
        report = gc_verifier.analyze_messages(build_messages(prompt_35))

        self.assertFalse(report.pass_status)
        self.assertEqual(report.meta_35["metadata_profile"], "chatgpt")
        self.assertIn(
            "Prompt #35 missing required identity fields: ai_generated_title",
            report.fail_reasons,
        )

    def test_local_ollama_prompt_35_requires_runtime_metadata(self):
        prompt_35 = f"""[THE BIG BANG]

ASSISTANT: gpt-oss:20b via Ollama

DEVELOPER: OpenAI

USER: John Blattner

{TIMESTAMP_LINE}
"""
        report = gc_verifier.analyze_messages(build_messages(prompt_35))

        self.assertFalse(report.pass_status)
        self.assertEqual(report.meta_35["metadata_profile"], "local_ollama")
        self.assertIn(
            "Prompt #35 missing required local Ollama metadata fields: RUNTIME, MODEL, LOCAL API ENDPOINT",
            report.fail_reasons,
        )

    def test_analyze_file_records_source_sha256(self):
        prompt_35 = f"""[THE BIG BANG]

ASSISTANT: gpt-oss:20b via Ollama

DEVELOPER: OpenAI

USER: John Blattner

LOCAL RUNTIME
RUNTIME: Ollama
LOCAL API ENDPOINT: http://localhost:11434/api
MODEL: gpt-oss:20b

{TIMESTAMP_LINE}
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "draft.md"
            path.write_text(build_markdown(build_messages(prompt_35)), encoding="utf-8")

            report = gc_verifier.analyze_file(str(path))

            self.assertTrue(report.pass_status)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), report.source_sha256)


class SuperpowerBranchParsingTests(unittest.TestCase):
    def test_inactive_alternative_user_branch_is_diagnostic_not_protocol_count(self):
        text = build_markdown(build_messages(build_chatgpt_prompt_35()))
        text += """
<details>
<summary>Alternative branch: USER: What were the causes of the Big Bang?</summary>

### USER
What were the causes of the Big Bang?

</details>
"""
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        report = gc_verifier.analyze_messages(messages, stats)

        self.assertTrue(report.pass_status)
        self.assertEqual(report.user_count, 35)
        self.assertEqual(report.assistant_count, 35)
        self.assertEqual(report.export_normalization["raw_user_count"], 36)
        self.assertEqual(report.export_normalization["active_raw_user_count"], 35)
        self.assertEqual(report.export_normalization["ignored_alternative_branch_count"], 1)
        self.assertEqual(report.export_normalization["ignored_alternative_branch_user_count"], 1)

    def test_deeper_role_headings_remain_valid_markdown_exports(self):
        text = build_markdown(build_messages(build_chatgpt_prompt_35()), heading_level=3)
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        report = gc_verifier.analyze_messages(messages, stats)

        self.assertTrue(report.pass_status)
        self.assertEqual(report.user_count, 35)
        self.assertEqual(report.assistant_count, 35)
        self.assertEqual(stats["raw_user_count"], 35)
        self.assertEqual(stats["raw_assistant_count"], 35)

    def test_open_alternative_branch_is_active_not_discarded(self):
        text = build_markdown(build_messages(build_chatgpt_prompt_35()))
        text += """
<details open>
<summary>Alternative branch: USER: What were the causes of the Big Bang?</summary>

### USER
What were the causes of the Big Bang?

</details>
"""
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        report = gc_verifier.analyze_messages(messages, stats)

        self.assertFalse(report.pass_status)
        self.assertEqual(report.user_count, 36)
        self.assertEqual(stats["ignored_alternative_branch_count"], 0)
        self.assertEqual(stats["open_alternative_branch_count"], 1)


class MarkZhaoParsingTests(unittest.TestCase):
    def test_verified_mark_structure_preserves_protocol_and_identity(self):
        text = build_mark_zhao(build_messages(build_chatgpt_prompt_35()))
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        report = gc_verifier.analyze_messages(messages, stats)

        self.assertTrue(report.pass_status)
        self.assertEqual(stats["source_format"], "mark_zhao_6.8.1")
        self.assertEqual(stats["source_conversation_uuid"], SYNTHETIC_CONVERSATION_ID)
        self.assertEqual(report.meta_35["conversation_id"], SYNTHETIC_CONVERSATION_ID)
        self.assertEqual(report.meta_35["conversation_id_header_comparison"], "match")
        self.assertEqual(report.user_count, 35)
        self.assertEqual(report.assistant_count, 35)
        self.assertNotIn("Powered by", messages[-1]["content"])

    def test_mark_response_fragments_merge_without_shifting_exchange(self):
        text = build_mark_zhao(
            [
                {"role": "user", "content": "What is a synthetic topic?"},
                {"role": "assistant", "content": "Visible preface."},
                {"role": "assistant", "content": "Visible continuation with [a citation](https://example.org/é)."},
                {"role": "user", "content": "Could you please explain a synthetic topic in depth?"},
                {"role": "assistant", "content": "Second response."},
            ]
        )
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)

        self.assertEqual([message["role"] for message in messages], ["user", "assistant", "user", "assistant"])
        self.assertEqual(stats["assistant_merge_count"], 1)
        self.assertIn("https://example.org/é", messages[1]["content"])
        self.assertEqual(stats["parse_errors"], [])

    def test_mark_inactive_branch_and_thoughts_are_excluded(self):
        text = build_mark_zhao(
            [
                {"role": "user", "content": "What is a synthetic topic?"},
                {"role": "assistant", "content": "Visible response."},
            ]
        )
        footer = "\n---\nPowered by [ChatGPT Exporter](https://www.chatgptexporter.com)\n"
        text = text.removesuffix(footer)
        text += """
<details>
<summary>Alternative branch: Response: inactive</summary>

## Response:
7/31/2026, 9:03:00 AM

Inactive alternative response.
</details>

## Thoughts:
7/31/2026, 9:04:00 AM

Hidden process.

---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
"""
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)

        self.assertEqual(len(messages), 2)
        self.assertEqual(stats["ignored_alternative_branch_count"], 1)
        self.assertEqual(stats["thoughts_ignored"], 1)
        self.assertNotIn("Hidden process", messages[-1]["content"])

    def test_mixed_or_orphan_mark_structure_fails_explicitly(self):
        mixed = """## USER
Legacy prompt.
## Prompt:
7/31/2026, 9:00:00 AM
Mark prompt.
"""
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(mixed)
        report = gc_verifier.analyze_messages(messages, stats)
        self.assertTrue(stats["parse_errors"])
        self.assertTrue(any("Malformed or ambiguous" in reason for reason in report.fail_reasons))

        orphan = build_mark_zhao([{"role": "assistant", "content": "Orphan response."}])
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(orphan)
        report = gc_verifier.analyze_messages(messages, stats)
        self.assertTrue(any("no preceding Prompt" in error for error in stats["parse_errors"]))
        self.assertFalse(report.pass_status)


class PromptStemTests(unittest.TestCase):
    def test_contextual_prompt_one_subject_is_informational(self):
        messages = build_messages(build_chatgpt_prompt_35())
        messages[0]["content"] = "What is the November Revolution in physics?"

        report = gc_verifier.analyze_messages(messages)

        self.assertTrue(report.pass_status)
        self.assertEqual(report.prompt_stem_results[0], (1, "OK"))
        self.assertTrue(report.prompt_1_contextualized)
        self.assertEqual(report.topic_q1, "the November Revolution in physics")
        self.assertEqual(report.topic_prompts_2_34, TOPIC)

    def test_prompt_one_must_retain_exact_what_is_frame(self):
        messages = build_messages(build_chatgpt_prompt_35())
        messages[0]["content"] = "Please explain the Big Bang."

        report = gc_verifier.analyze_messages(messages)

        self.assertFalse(report.pass_status)
        self.assertEqual(report.prompt_stem_results[0], (1, "MISMATCH"))
        self.assertIn("One or more prompts did not match expected stem", report.fail_reasons)


class StrictPrompt35Tests(unittest.TestCase):
    def test_conversation_id_is_parsed_validated_and_positioned_after_title(self):
        report = gc_verifier.analyze_messages(
            build_messages(build_chatgpt_prompt_35())
        )

        self.assertTrue(report.pass_status)
        self.assertTrue(report.meta_35["conversation_id_present"])
        self.assertEqual(report.meta_35["conversation_id_status"], "valid")
        self.assertTrue(report.meta_35["conversation_id_position_ok"])

    def test_blank_placeholder_invalid_and_misplaced_conversation_ids_fail(self):
        cases = {
            "blank": "CONVERSATION ID:",
            "placeholder": "CONVERSATION ID: (ENTER FULL CHATGPT CONVERSATION UUID HERE)",
            "invalid": "CONVERSATION ID: NOT-A-UUID",
        }
        for label, replacement in cases.items():
            with self.subTest(label=label):
                prompt_35 = build_chatgpt_prompt_35().replace(
                    f"CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}",
                    replacement,
                )
                report = gc_verifier.analyze_messages(build_messages(prompt_35))
                self.assertFalse(report.pass_status)
                self.assertIn(
                    report.meta_35["conversation_id_status"],
                    {"incomplete", "invalid"},
                )

        misplaced = build_chatgpt_prompt_35().replace(
            f"CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}\n\n",
            "",
        ).replace(
            "DEVELOPER: OpenAI",
            f"CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}\n\nDEVELOPER: OpenAI",
        )
        report = gc_verifier.analyze_messages(build_messages(misplaced))
        self.assertFalse(report.pass_status)
        self.assertFalse(report.meta_35["conversation_id_position_ok"])
        self.assertIn(
            "Prompt #35 CONVERSATION ID must appear immediately after AI-GENERATED TITLE",
            report.fail_reasons,
        )

    def test_legacy_absence_does_not_change_document_status(self):
        legacy_prompt = build_chatgpt_prompt_35().replace(
            f"CONVERSATION ID: {SYNTHETIC_CONVERSATION_ID}\n\n",
            "",
        )
        report = gc_verifier.analyze_messages(build_messages(legacy_prompt))

        self.assertTrue(report.pass_status)
        self.assertFalse(report.meta_35["conversation_id_present"])
        self.assertEqual(report.meta_35["conversation_id_status"], "absent")
        self.assertFalse(any("CONVERSATION ID" in reason for reason in report.fail_reasons))
        self.assertFalse(
            any("conversation_id" in line for line in gc_verifier.format_file_report(report))
        )

    def test_mark_header_mismatch_is_advisory(self):
        prompt_35 = build_chatgpt_prompt_35().replace(
            SYNTHETIC_CONVERSATION_ID,
            OTHER_SYNTHETIC_CONVERSATION_ID,
        )
        text = build_mark_zhao(build_messages(prompt_35))
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        report = gc_verifier.analyze_messages(messages, stats)

        self.assertTrue(report.pass_status)
        self.assertEqual(report.meta_35["conversation_id_header_comparison"], "mismatch")
        self.assertTrue(any("Mark Zhao" in warning for warning in report.warnings))

    def test_unquoted_ai_generated_title_fails(self):
        prompt_35 = build_chatgpt_prompt_35().replace(
            'AI-GENERATED TITLE: "The Big Bang"',
            "AI-GENERATED TITLE: The Big Bang",
        )
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertFalse(report.pass_status)
        self.assertIn(
            "Prompt #35 AI-GENERATED TITLE must be quoted", report.fail_reasons
        )

    def test_placeholder_ai_generated_title_fails(self):
        prompt_35 = build_chatgpt_prompt_35().replace(
            'AI-GENERATED TITLE: "The Big Bang"',
            'AI-GENERATED TITLE: "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"',
        )
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertFalse(report.pass_status)
        self.assertTrue(
            any("unresolved placeholder values" in reason for reason in report.fail_reasons)
        )

    def test_summary_request_must_end_terminal_timestamp_line(self):
        prompt_35 = build_chatgpt_prompt_35().replace(
            " - Could you please provide a summary of this conversation?",
            "",
        )
        prompt_35 += "\nCould you please provide a summary of this conversation?\n"
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertFalse(report.pass_status)
        self.assertIn(
            "Prompt #35 TIMESTAMP line must be the final nonempty line",
            report.fail_reasons,
        )
        self.assertIn(
            "Prompt #35 closing summary request must end the terminal TIMESTAMP line",
            report.fail_reasons,
        )

    def test_malformed_human_timestamp_fails(self):
        prompt_35 = build_chatgpt_prompt_35().replace(
            "Monday, June 29th, 2026", "Tuesday, June 29th, 2026"
        )
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertFalse(report.pass_status)
        self.assertEqual(
            report.timestamp_diagnostic["timestamp_consistency_status"], "unparseable"
        )
        self.assertIn(
            "Prompt #35 timestamp metadata is malformed or inconsistent",
            report.fail_reasons,
        )

    def test_inconsistent_unix_timestamp_fails(self):
        prompt_35 = build_chatgpt_prompt_35().replace(
            "UNIX TIMESTAMP: 1782748143", "UNIX TIMESTAMP: 1782748144"
        )
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertFalse(report.pass_status)
        self.assertEqual(
            report.timestamp_diagnostic["timestamp_consistency_status"], "inconsistent"
        )

    def test_recognized_transitional_pre_unix_timestamp_remains_nonfatal(self):
        transitional = (
            "TIMESTAMP: Monday, June 29th, 2026 at 15:49:03 UTC (+00:00) - "
            "RFC 2822: Mon, 29 Jun 2026 15:49:03 +0000 - "
            "ISO 8601: 2026-06-29T15:49:03.123000Z - "
            "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
            "Could you please provide a summary of this conversation?"
        )
        prompt_35 = build_chatgpt_prompt_35().replace(TIMESTAMP_LINE, transitional)
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertTrue(report.pass_status)
        self.assertEqual(
            report.timestamp_diagnostic["timestamp_convention_status"],
            "transitional_pre_unix_timestamp",
        )

    def test_recognized_legacy_mixed_offset_timestamp_remains_nonfatal(self):
        legacy = (
            "TIMESTAMP: Monday, June 29th, 2026 at 11:49:03 EDT (-04:00) - "
            "RFC 2822: Mon, 29 Jun 2026 11:49:03 -0400 - "
            "ISO 8601: 2026-06-29T11:49:03.123000Z - "
            "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
            "Could you please provide a summary of this conversation?"
        )
        prompt_35 = build_chatgpt_prompt_35().replace(TIMESTAMP_LINE, legacy)
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertTrue(report.pass_status)
        self.assertEqual(
            report.timestamp_diagnostic["timestamp_convention_status"],
            "legacy_mixed_offset_iso8601",
        )

    def test_recognized_unlabeled_legacy_unix_offset_remains_nonfatal(self):
        legacy = (
            "TIMESTAMP: Wednesday, May 14th, 2025 at 23:42:59 - "
            "RFC 2822: Wed, 14 May 2025 23:42:59 +0000 - "
            "ISO 8601: 2025-05-14T23:42:59.372000Z - "
            "UNIX TIMESTAMP: 1747280579 - "
            "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
            "Could you please provide a summary of this conversation?"
        )
        prompt_35 = build_chatgpt_prompt_35().replace(TIMESTAMP_LINE, legacy)
        report = gc_verifier.analyze_messages(build_messages(prompt_35))
        self.assertTrue(report.pass_status)
        self.assertEqual(
            report.timestamp_diagnostic["timestamp_convention_status"],
            "unrecognized_timestamp",
        )
        self.assertTrue(
            report.timestamp_diagnostic["recognized_historical_offset_pattern"]
        )


class ExportSafetyTests(unittest.TestCase):
    def test_export_destination_inside_archive_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            archive = Path(tmpdir) / "GC TEXT FILES"
            archive.mkdir()
            with mock.patch.multiple(
                gc_verifier,
                DEFAULT_ARCHIVE_ROOT=Path(tmpdir) / "default" / "GC TEXT FILES",
                SOURCE_ARCHIVE_ROOT=archive,
            ):
                with self.assertRaisesRegex(ValueError, "outside GC TEXT FILES"):
                    gc_verifier.validate_export_directory(archive / "reports")

    def test_packaged_app_uses_stable_default_archive_location(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            actual_archive = Path(tmpdir) / "Documents" / "GRAND CHRONOLOGY" / "GC TEXT FILES"
            actual_archive.mkdir(parents=True)
            bundle_relative_archive = (
                Path(tmpdir)
                / "Applications"
                / "Grand Chronology Verifier.app"
                / "GC TEXT FILES"
            )
            with mock.patch.multiple(
                gc_verifier,
                DEFAULT_ARCHIVE_ROOT=actual_archive,
                SOURCE_ARCHIVE_ROOT=bundle_relative_archive,
            ):
                with self.assertRaisesRegex(ValueError, "outside GC TEXT FILES"):
                    gc_verifier.validate_export_directory(actual_archive / "reports")

    def test_direct_writer_discovers_relocated_archive_from_report_path(self):
        report = gc_verifier.analyze_messages(
            build_messages(build_chatgpt_prompt_35())
        )
        report.filename = "test.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            archive = Path(tmpdir) / "relocated" / "GC TEXT FILES"
            destination = archive / "reports"
            report.path = str(archive / "topic" / "test.md")
            with mock.patch.multiple(
                gc_verifier,
                DEFAULT_ARCHIVE_ROOT=Path(tmpdir) / "default" / "GC TEXT FILES",
                SOURCE_ARCHIVE_ROOT=Path(tmpdir) / "source" / "GC TEXT FILES",
            ):
                with self.assertRaisesRegex(ValueError, "outside GC TEXT FILES"):
                    gc_verifier.write_summary_json([report], str(destination))
            self.assertFalse(destination.exists())

    def test_symlinked_destination_into_archive_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            archive = Path(tmpdir) / "GC TEXT FILES"
            archive.mkdir()
            link = Path(tmpdir) / "archive-link"
            link.symlink_to(archive, target_is_directory=True)
            with mock.patch.multiple(
                gc_verifier,
                DEFAULT_ARCHIVE_ROOT=Path(tmpdir) / "default" / "GC TEXT FILES",
                SOURCE_ARCHIVE_ROOT=Path(tmpdir) / "source" / "GC TEXT FILES",
            ):
                with self.assertRaisesRegex(ValueError, "outside GC TEXT FILES"):
                    gc_verifier.validate_export_directory(
                        link / "reports",
                        [archive / "topic" / "test.md"],
                    )

    def test_external_destination_remains_allowed(self):
        report = gc_verifier.analyze_messages(
            build_messages(build_chatgpt_prompt_35())
        )
        report.filename = "test.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            archive = Path(tmpdir) / "GC TEXT FILES"
            report.path = str(archive / "topic" / "test.md")
            destination = Path(tmpdir) / "reports"
            created = gc_verifier.write_summary_json([report], str(destination))
            self.assertTrue(Path(created).exists())
            self.assertEqual(Path(created).parent, destination)

    def test_exports_do_not_silently_overwrite_existing_files(self):
        report = gc_verifier.analyze_messages(
            build_messages(build_chatgpt_prompt_35())
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            first = gc_verifier.write_summary_json([report], tmpdir)
            second = gc_verifier.write_summary_json([report], tmpdir)

            self.assertNotEqual(first, second)
            self.assertTrue(Path(first).exists())
            self.assertTrue(Path(second).exists())
            self.assertEqual(Path(second).name, "audit_summary (1).json")

    def test_html_export_accepts_boolean_metadata_diagnostics(self):
        report = gc_verifier.analyze_messages(
            build_messages(build_chatgpt_prompt_35())
        )
        report.filename = "test.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            created = gc_verifier.export_selected_artifacts(
                [report], tmpdir, {"summary_html"}
            )
            html_path = Path(created["summary_html"])
            self.assertTrue(html_path.exists())
            self.assertIn(
                "prompt_1_contextualized",
                html_path.read_text(encoding="utf-8"),
            )


class CurrentExporterCompatibilityTests(unittest.TestCase):
    def test_response_headers_and_both_automatic_preference_labels(self):
        suffixes = ("", "gpt-6-thinking", "gpt-6-2-thinking", "gpt-6-2-thinking-wm",
                    "gpt-6-2", "gpt-6.3-astra-wm")
        for label in ("HIGHER INTELLIGENCE", "AUTOMATIC HIGHER INTELLIGENCE"):
            for value in ("ON", "OFF"):
                model = "GPT-6.2 Sol" if value == "ON" else "GPT-6.3 Astra"
                effort = "EXTRA HIGH" if value == "ON" else "LIGHT"
                extras = {"MODEL": model, "THINKING EFFORT": effort, label: value,
                          "EXPERIMENT": "Synthetic validation",
                          "EXPERIMENT DESCRIPTION": "Inspect all response interiors."}
                fields = "\n".join(f"{key}: {item}" for key, item in extras.items())
                prompt = build_chatgpt_prompt_35().strip().replace("GPT-5.5", model).replace(
                    TIMESTAMP_LINE, fields + "\n\n" + TIMESTAMP_LINE)
                original = build_messages(prompt)
                original[1]["content"] += "\n\nWorked\n\n```text\n## Response:\n```\n\n7/31/2026, 9:03 AM · gpt-6-2"
                for token in suffixes:
                    with self.subTest(label=label, value=value, token=token):
                        suffix = " · " + token if token else ""
                        text = re.sub(r"(## Response:\n\n[^\n]+AM)", lambda m: m[1] + suffix,
                                      build_mark_zhao(original))
                        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
                        self.assertEqual(stats["parse_errors"], [])
                        self.assertEqual(messages, original)
                        report = gc_verifier.analyze_messages(messages, stats)
                        self.assertTrue(report.pass_status, report.fail_reasons)
                        self.assertEqual(report.prompt_35_raw_block, prompt)
                        self.assertEqual(report.meta_35_extras, extras)

    def test_new_suffixes_are_response_only_and_exact(self):
        source = build_mark_zhao(build_messages(build_chatgpt_prompt_35()))
        for role, suffix in [("Prompt", " · gpt-6-2"), ("Thought", " · gpt-6-2-thinking-wm"),
                             ("Response", " · gpt-6x3-astra-wm"), ("Response", " · GPT-6-2"),
                             ("Response", " · gpt-6-2 comment"), ("Response", " · gpt-6-2-wm"),
                             ("Response", "  · gpt-6-2"), ("Response", " · gpt-6-2 · gpt-6-2")]:
            with self.subTest(role=role, suffix=suffix):
                time = "7/31/2026, 9:02:00 AM"
                if role == "Thought":
                    text = source.replace("## Response:", f"## Thought:\n\n{time}{suffix}\n\nText\n\n## Response:", 1)
                else:
                    if role == "Prompt":
                        time = time.replace("9:02", "9:01")
                    text = source.replace(time, time + suffix, 1)
                messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
                self.assertEqual(len(stats["parse_errors"]), 1)
                self.assertFalse(gc_verifier.analyze_messages(messages, stats).pass_status)

    def test_both_preference_spellings_preserve_conflicting_observations(self):
        prompt = build_chatgpt_prompt_35().replace(
            TIMESTAMP_LINE, "HIGHER INTELLIGENCE: OFF\nAUTOMATIC HIGHER INTELLIGENCE: ON\n" + TIMESTAMP_LINE)
        report = gc_verifier.analyze_messages(build_messages(prompt))
        self.assertTrue(report.pass_status)
        self.assertEqual(report.meta_35_extras["HIGHER INTELLIGENCE"], "OFF")
        self.assertEqual(report.meta_35_extras["AUTOMATIC HIGHER INTELLIGENCE"], "ON")

    def test_observed_model_suffix_preserves_messages_and_metadata(self):
        prompt = build_chatgpt_prompt_35().replace("GPT-5.5", "GPT-6").replace(
            TIMESTAMP_LINE,
            "MODEL: GPT-6\nTHINKING EFFORT: HIGH\nLAYOUT AND VISUALS: SIMPLE\n" + TIMESTAMP_LINE,
        )
        original = build_messages(prompt)
        text = build_mark_zhao(original)
        text = re.sub(r"(## Response:\s*\n[^\n]+AM)", r"\1 · gpt-6-thinking", text)
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        self.assertEqual(messages, [{**message, "content": message["content"].strip()} for message in original])
        self.assertEqual(stats["parse_errors"], [])
        report = gc_verifier.analyze_messages(messages, stats)
        self.assertTrue(report.pass_status)
        self.assertEqual(report.meta_35_extras["LAYOUT AND VISUALS"], "SIMPLE")
        self.assertEqual(report.meta_35_extras["MODEL"], "GPT-6")
        self.assertEqual(report.timestamp_diagnostic["current_convention_status"], "current")

    def test_timestamp_suffix_is_bounded(self):
        for line in ("7/31/2026, 9:03 AM", "7/31/2026, 9:03:00 pm",
                     "7/31/2026, 9:03:00 PM · gpt-6-thinking",
                     "12/1/2026, 10:43:10 PM · gpt-6-2-thinking"):
            with self.subTest(line=line):
                content, error = gc_verifier._strip_mark_message_timestamp(line + "\nBody.")
                self.assertIsNone(error)
                self.assertEqual(content, "Body.")
        for suffix in (" · gpt-6", " · GPT-6-thinking", " - gpt-6-thinking",
                       " · gpt-6-thinking extra", " commentary", " · ", " · GPT-6-2-thinking",
                       " · gpt-6.2-thinking", " · gpt-6-2-thinking extra"):
            with self.subTest(suffix=suffix):
                line = "7/31/2026, 9:03:00 PM" + suffix
                text = build_mark_zhao(build_messages(build_chatgpt_prompt_35())).replace(
                    "7/31/2026, 9:02:00 AM", line, 1)
                messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
                self.assertTrue(stats["parse_errors"])
                self.assertFalse(gc_verifier.analyze_messages(messages, stats).pass_status)
        self.assertIsNotNone(gc_verifier._strip_mark_message_timestamp("Body without timestamp.")[1])

    def test_fenced_roles_and_branch_examples_preserve_content_in_both_formats(self):
        sample = (
            "## Prompt:\n7/31/2026, 9:00:00 AM\nLiteral prompt.\n"
            "## USER\n## ASSISTANT\n## Response:\n## Thoughts:\n"
            "<details>\n<summary>Alternative branch: example</summary>\n"
            "## USER\nExample only.\n</details>\n"
            f"**Link:** [https://chatgpt.com/c/{OTHER_SYNTHETIC_CONVERSATION_ID}]"
            f"(https://chatgpt.com/c/{OTHER_SYNTHETIC_CONVERSATION_ID})\n"
        )
        for builder in (build_mark_zhao, build_markdown):
            for opening, closing in (("```markdown", "```"), ("~~~text", "~~~~"),
                                     ("   ````python", "   `````")):
                for newline in ("\n", "\r\n"):
                    with self.subTest(builder=builder.__name__, opening=opening, newline=newline):
                        original = build_messages(build_chatgpt_prompt_35())
                        original[1]["content"] = "Visible Worked preface.\n" + opening + "\n" + sample + closing + "\nVisible answer."
                        text = builder(original).replace("\n", newline)
                        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
                        self.assertEqual(len(messages), 70)
                        self.assertEqual(messages[1]["content"].replace("\r\n", "\n"), original[1]["content"])
                        self.assertEqual(stats["raw_user_count"], 35)
                        self.assertEqual(stats["raw_assistant_count"], 35)
                        self.assertEqual(stats["raw_thoughts_count"], 0)
                        self.assertEqual(stats["ignored_alternative_branch_count"], 0)
                        self.assertEqual(stats["parse_errors"], [])
                        self.assertTrue(gc_verifier.analyze_messages(messages, stats).pass_status)

    def test_fence_closing_rules_and_unclosed_fence(self):
        for opening, invalid_close, valid_close in (("````", "```", "````"),
                                                   ("~~~", "```", "~~~"),
                                                   ("```", "``` text", "```")):
            with self.subTest(opening=opening, invalid_close=invalid_close):
                text = f"{opening}\n{invalid_close}\n## USER\n{valid_close}\n## USER\nReal."
                self.assertEqual(gc_verifier._markdown_role_counts(text)["user"], 1)
        text = "## USER\nReal.\n```\n## ASSISTANT\nNot a turn.\n"
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(text)
        self.assertEqual(len(messages), 1)
        self.assertIn("## ASSISTANT", messages[0]["content"])
        self.assertFalse(gc_verifier.analyze_messages(messages, stats).pass_status)
        # A backtick in a backtick fence's info string prevents an opening fence.
        self.assertEqual(gc_verifier._markdown_role_counts("```bad`info\n## USER\n")["user"], 1)

    def test_real_branch_retains_fenced_examples_without_counting_them(self):
        for builder, role in ((build_mark_zhao, "## Prompt:"), (build_markdown, "## USER")):
            original = build_messages(build_chatgpt_prompt_35())
            original[1]["content"] += "\n<details open>\n<summary>Alternative branch: active</summary>\n```\n" + role + "\n```\n</details>"
            messages, stats = gc_verifier.parse_transcript_markdown_with_stats(builder(original))
            self.assertEqual(stats["open_alternative_branch_count"], 1)
            self.assertEqual(stats["raw_user_count"], 35)
            self.assertIn(role, messages[1]["content"])
            self.assertTrue(gc_verifier.analyze_messages(messages, stats).pass_status)

    def test_generic_reports_use_neutral_label_and_preserve_machine_fields(self):
        import json
        messages, stats = gc_verifier.parse_transcript_markdown_with_stats(
            build_mark_zhao(build_messages(build_chatgpt_prompt_35())))
        report = gc_verifier.analyze_messages(messages, stats)
        report.filename = "synthetic.md"
        for text in ("\n".join(gc_verifier.format_file_report(report)),
                     gc_verifier.format_protocol_report(report)):
            self.assertIn("Export normalization", text)
            self.assertNotIn("Superpower export normalization", text)
        with tempfile.TemporaryDirectory() as tmpdir:
            created = gc_verifier.export_selected_artifacts(
                [report], tmpdir, {"summary_html", "summary_json", "summary_csv", "file_json", "file_csv"})
            html = Path(created["summary_html"]).read_text()
            self.assertIn("Export normalization", html)
            self.assertNotIn("Superpower export normalization", html)
            data = json.loads(Path(created["summary_json"]).read_text())
            self.assertIn("mark_zhao_6.8.1", json.dumps(data))
            self.assertIn("superpower_export_normalized", json.dumps(data))
            self.assertTrue(Path(created["summary_csv"]).stat().st_size)


    @unittest.skipUnless(gc_verifier.HAVE_RL, "ReportLab is optional")
    def test_pdf_generation_uses_neutral_normalization_label(self):
        report = gc_verifier.analyze_messages(build_messages(build_chatgpt_prompt_35()))
        report.filename = "synthetic.md"
        rows = []
        real_table = gc_verifier.RLTable

        def capture_table(data, *args, **kwargs):
            rows.extend(str(row) for row in data)
            return real_table(data, *args, **kwargs)

        with tempfile.TemporaryDirectory() as tmpdir:
            with mock.patch.object(gc_verifier, "RLTable", side_effect=capture_table):
                created = gc_verifier.export_selected_artifacts([report], tmpdir, {"summary_pdf"})
            self.assertNotIn("summary_pdf_error", created)
            self.assertTrue(Path(created["summary_pdf"]).read_bytes().startswith(b"%PDF-"))
        self.assertTrue(any("Export normalization" in row for row in rows))
        self.assertFalse(any("Superpower export normalization" in row for row in rows))

    def test_pdf_unavailable_keeps_html_fallback(self):
        report = gc_verifier.analyze_messages(build_messages(build_chatgpt_prompt_35()))
        with tempfile.TemporaryDirectory() as tmpdir:
            with mock.patch.object(gc_verifier, "HAVE_RL", False):
                created = gc_verifier.export_selected_artifacts([report], tmpdir, {"summary_pdf"})
            self.assertIn("reportlab not available", created["summary_pdf_error"])
            self.assertIn("Export normalization", Path(created["summary_html"]).read_text())


if __name__ == "__main__":
    unittest.main()
