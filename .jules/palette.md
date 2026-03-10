## 2025-03-10 - Accessible Tooltips for Disabled Icon Buttons
**Learning:** In Material-UI (MUI), a `Tooltip` wrapping a disabled element (like an `IconButton`) will not trigger because disabled elements do not fire pointer events.
**Action:** Always wrap the disabled `IconButton` inside a `<span>` element within the `Tooltip` to ensure the tooltip remains accessible and interactive even when the button is inactive.

## 2025-03-10 - Chat Input IME Composition Handling
**Learning:** For chat inputs using `onKeyDown` to send messages on 'Enter', users with CJK (Chinese, Japanese, Korean) Input Method Editors (IMEs) may accidentally send premature messages while composing text.
**Action:** Always check `!e.nativeEvent.isComposing` in the `onKeyDown` handler before preventing default and submitting the message to ensure composition is complete before sending.
