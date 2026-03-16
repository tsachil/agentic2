## 2025-03-16 - Material-UI Tooltips on Disabled Elements
**Learning:** In Material-UI (MUI), disabled elements do not fire pointer events (like hover). Therefore, if a `Tooltip` wraps a disabled element like an `IconButton` (e.g., when a chat send button is disabled due to empty input), the tooltip will not trigger, hiding useful feedback from the user.
**Action:** Always wrap the disabled element (e.g., `<IconButton>`) inside a `<span>` element when wrapping it with a `<Tooltip>` to ensure the tooltip remains functional regardless of the button's disabled state.
