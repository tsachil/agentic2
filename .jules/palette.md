## 2025-03-15 - [MUI Disabled IconButton Tooltip]
**Learning:** In Material-UI (MUI), disabled elements like `IconButton` do not trigger hover events. To display a tooltip over a disabled button, you must wrap the button in a `<span>` element.
**Action:** When adding `Tooltip` to potentially disabled buttons (e.g. submit buttons that show loading state), wrap the inner button with a `<span>` so the tooltip still appears and explains why it's disabled or just shows the normal hint.
