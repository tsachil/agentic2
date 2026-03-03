
## 2024-05-15 - Chat Input & IconButton UX Improvements
**Learning:** In React, `onKeyDown` handlers for chat inputs must check `!e.nativeEvent.isComposing` to prevent premature message sending during IME composition (e.g., CJK languages). Additionally, in Material-UI (MUI), disabled elements (like `IconButton`) do not fire pointer events, causing `Tooltip`s to fail.
**Action:** Always include `!e.nativeEvent.isComposing` in "Enter to send" logic. Always wrap disabled MUI buttons in a `<span>` if they need a `Tooltip` (e.g., explaining why it's disabled or showing a shortcut).
