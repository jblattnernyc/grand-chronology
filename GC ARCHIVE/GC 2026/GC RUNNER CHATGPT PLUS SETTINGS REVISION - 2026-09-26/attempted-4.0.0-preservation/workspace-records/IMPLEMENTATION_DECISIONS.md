# Implementation decisions

## Release and source

Runner 4.0.0 is a major release because emitted setting labels and order change under explicit owner approval. The source remains in GC APPS/GC RUNNER/gc_runner.py. APP_VERSION remains the release authority; the existing builder derives the bundle and DMG identity. The active PyInstaller specification and current guides now agree on `com.johnblattner.grandchronology.v4_0`. No build or installation occurred.

## State compatibility

- Keep all existing known state keys. Relocated fields use their original keys. Retired appearance, contrast, accent color, pet, Higher Intelligence, and Canvas fields stay in the JSON but have no standard Plus controls or emitted lines.
- Preserve every unknown top-level key on resave, including old icon-color and memory fields. An unknown key named extra_state is also preserved; it is not reserved in the saved format.
- Preserve exact model, effort, language, and setting strings. Remove model alias upgrades and unfamiliar-value fallback. Fresh presets do not overwrite old selections. The owner must review any retained legacy terminology against the actual session.
- When Enable memory is absent, any legacy memory ON yields ON; explicit Enable memory wins. Original legacy keys remain recoverable. Unrecognized legacy memory values stop loading rather than produce an invented selection.
- Invalid JSON, field types, progress, profiles, or inclusion modes stop loading with a clear error before autosave. The file is not modified. This protects invalid input rather than silently replacing it with a new session.
- Preserve atomic/debounced saving. Reset progress keeps details; Hard reset deliberately clears details and retained legacy keys, as documented.
- Use only synthetic temporary state in tests. The actual personal state was neither read nor written during source/GUI testing.

## UI and metadata

Model and Thinking effort are editable composer records beside identity. General and Personalization follow the evidence mapping in ASSESSMENT.md. The long custom-instruction label, inclusion controls, and editor occupy separate rows. Existing None/Custom controls are local inclusion choices, not purported ChatGPT settings. Text remains stored when None is selected.

Current controls display unknown saved choices explicitly. Model, effort, language, and base style can be typed manually. Project presets remain distinct from actual account defaults. The selected session values remain the owner's responsibility.

An explicit Local Ollama profile uses manual runtime/model/endpoint metadata and hides Plus settings. It preserves the approved title/ID exception and never connects to the endpoint. Switching profiles retains both sets of values. The assistant and developer identity are not silently changed on switching. Existing experimental records and external Ollama applications were not changed.

Prompt labels are uppercase, with current wording and order. Preserved metadata includes bracketed topic, quoted title and immediately following canonical ChatGPT UUID when applicable, Assistant/Developer/User, one copy-time terminal timestamp, and the exact closing summary request. Prompts 1–34 are unchanged.

## Documentation and interoperability

Updated all seven requested canonical/user/changelog documents and the active package specification. The Runner USER_GUIDE.md had read-only Unix permissions; owner-write was temporarily enabled for the expressly authorized edit and its prior read-only mode was restored. No filesystem immutable flag was set or cleared.

The Verifier accepted synthetic complete old, revised, and Local Ollama sessions and parsed the renamed fields. No demonstrated incompatibility required a Verifier change, so its source and tests remain unchanged. The dated semantic contract remains historical evidence; the proposed successor is described in ASSESSMENT.md.
