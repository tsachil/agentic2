## 2024-05-22 - MUI Grid v7 API Changes
**Learning:** MUI v7's `Grid` component (formerly Grid2) drops the `item` prop and replaces breakpoint props (`xs`, `md`) with a single `size` object prop (e.g., `size={{ xs: 12 }}`). This breaks existing layouts if not updated.
**Action:** When working with bleeding-edge MUI versions, verify Grid API syntax immediately.

## 2024-05-22 - Async Button Feedback
**Learning:** Users can easily double-submit or feel uncertain during async operations if the submit button lacks a loading state. Adding a spinner and disabled state is a high-impact, low-effort micro-interaction.
**Action:** Always wrap async form submissions in a try/finally block that toggles a `submitting` state on the primary action button.

## 2025-02-17 - Disabled Spinner Contrast
**Learning:** Using `color="inherit"` on a spinner inside a disabled button results in low contrast (grey on grey/light grey), making it hard to see.
**Action:** Use a specific color for the spinner or use a dedicated loading button component that handles contrast correctly in disabled states.

## 2025-05-22 - Action Button Context
**Learning:** In lists of items (like agent cards), buttons with generic labels like "Manage" or "Chat" are confusing for screen reader users as they hear them repeated without context.
**Action:** Always append the item name to the aria-label, e.g., `aria-label={\`Manage \${agent.name}\`}`.

## 2025-05-23 - Chat Input UX & Accessibility
**Learning:** For chat interfaces, using a multiline `TextField` that sends on `Enter` (but allows newlines with `Shift+Enter`) significantly improves the user experience for composing longer messages. Crucially, checking `!e.nativeEvent.isComposing` in the `onKeyDown` handler is essential to prevent premature submission during IME composition (e.g., when typing in CJK languages).
**Action:** Always implement chat inputs as multiline text fields with `onKeyDown` handlers that respect `isComposing` state and `Shift` key modifier.
