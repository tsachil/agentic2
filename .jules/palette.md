## 2025-03-05 - Wrapping Disabled Material UI Elements
**Learning:** In Material-UI (MUI), disabled elements do not fire pointer events. Wrapping them in a `Tooltip` causes the tooltip to fail when the element is disabled.
**Action:** Always wrap disabled elements inside a `<span>` element if they are the direct child of a `Tooltip` to ensure the tooltip is still accessible to the user explaining why the element is disabled or its function.

## 2025-03-05 - Safe Keyboard Submit in Chat Inputs
**Learning:** Multiline inputs relying on `Enter` to submit can mistakenly fire early while the user is using CJK inputs or IMEs that rely on composing events.
**Action:** When handling `Enter` key presses, check `!e.nativeEvent.isComposing` to prevent premature message sending during IME composition.
