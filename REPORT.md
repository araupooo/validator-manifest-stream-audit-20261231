# Validator Manifest Stream Audit

Primary sources https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/subscription-methods/subscribe and validator manifest docs https://xrpl.org/docs/concepts/networks-and-servers/validators

Manifests bind master key to ephemeral signing key with monotonic sequence; higher sequence supersedes, replay/stale rejected, master mismatch rejected, domain attestation optional but checked when present.

Cases rotation_accepted, replay_rejected, stale_rejected, master_mismatch_rejected, domain_present. Synthetic. Reproduce python3 check_manifest.py
