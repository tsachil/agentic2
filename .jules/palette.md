## 2025-03-09 - Ensure Tooltips Show on Disabled Buttons
**Learning:** In Material-UI (MUI), disabled elements do not fire pointer events, so wrapping an `IconButton` or `Button` with a `Tooltip` won't trigger the tooltip when disabled. This hurts accessibility, as users can't see why a button is disabled.
**Action:** Always wrap disabled elements with a `<span>` inside the `Tooltip` component to ensure pointer events correctly bubble up and trigger the tooltip.

## 2025-03-09 - Accessible Multiline Input & IME Support
**Learning:** Native `onKeyDown` triggers in chat inputs during IME composition (e.g. CJK input) can result in premature message sending. Additionally, Shift+Enter should create a newline instead of sending the message.
**Action:** In `onKeyDown` handlers for `TextField`, verify `!e.nativeEvent.isComposing` before treating 'Enter' as a send action. Also check `!e.shiftKey` to maintain standard multiline behavior.