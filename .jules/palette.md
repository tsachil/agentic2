## 2026-03-14 - AgentChat Input UX and A11y
**Learning:** To prevent premature submissions during IME composition (e.g., non-Latin keyboards) when handling 'Enter' on React text inputs, check `!e.nativeEvent.isComposing`. In MUI, to ensure a `Tooltip` triggers on a disabled element like `IconButton`, it must be wrapped in a `<span>` since disabled elements don't fire pointer events.
**Action:** Always wrap disabled components inside `Tooltip` with a `<span>` in MUI, and handle `isComposing` natively for keyboard text inputs sending with Enter.
