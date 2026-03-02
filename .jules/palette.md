## 2024-10-25 - Chat Accessibility and IME Composition
**Learning:** Chat message lists need `role="log"`, `aria-live="polite"`, and `aria-relevant="additions"` to properly announce incoming messages to screen readers. Additionally, `onKeyDown` handlers on text inputs need to check `!e.nativeEvent.isComposing` to prevent premature message submission during IME composition (e.g., CJK languages).
**Action:** Add these ARIA attributes to all dynamic log/chat lists and always check `isComposing` before handling Enter key submissions on inputs.
