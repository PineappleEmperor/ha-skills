---
paths:
  - "custom_components/**"
---

# Home Assistant custom integration rules

- Invoke the `ha-integration` skill before modifying integration code (and re-invoke after `/compact`).
- Keep `quality_scale.yaml` honest and verify Home Assistant APIs at `contributors.home-assistant.io`.
- Public function and class docstrings are ONE line; only module docstrings may span multiple lines.
