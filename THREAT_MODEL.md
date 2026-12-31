# Threat Model

| Threat | Mitigation | Case |
|---|---|---|
| Replay old manifest | Sequence monotonicity | replay_rejected, stale_rejected |
| Key substitution | Master binding | master_mismatch_rejected |
| Rotation failure | Accept higher sequence | rotation_accepted |
