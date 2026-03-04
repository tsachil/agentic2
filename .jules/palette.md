## 2024-05-24 - Accessibility improvements for chat interfaces
**Learning:** Screen readers need context when new content is dynamically added to the screen, like in a chat interface. Using `role="log"`, `aria-live="polite"`, and `aria-relevant="additions"` on the list element provides proper announcements for incoming messages.
**Action:** Always add these attributes to chat message lists to ensure accessibility for screen reader users.

## 2024-05-24 - Handling CJK and IME input on Enter key
**Learning:** Checking `!e.nativeEvent.isComposing` in `onKeyDown` handlers prevents premature message sending during CJK (Chinese, Japanese, Korean) IME composition when the user presses Enter to confirm characters.
**Action:** Always check `!isComposing` along with the `Enter` key condition for chat inputs.

## 2024-05-24 - MUI Tooltip on disabled elements
**Learning:** Disabled elements do not fire pointer events, which prevents Material-UI (MUI) Tooltips from appearing. Wrapping the disabled button inside a `<span>` allows the Tooltip to trigger correctly.
**Action:** Always wrap disabled action elements in a `<span>` when providing an explanatory Tooltip.
