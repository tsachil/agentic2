## 2024-03-06 - Material-UI Tooltips on Disabled Elements & React IME Composition
**Learning:**
1. In Material-UI, `Tooltip` components do not trigger when wrapped around a disabled element (like an `IconButton`) because disabled elements don't fire pointer events. To show tooltips on disabled elements, you must wrap the disabled element in a `<span>`.
2. When creating chat inputs using `onKeyDown` instead of `onKeyPress` (which is deprecated), capturing the 'Enter' key without a shift modifier can accidentally fire prematurely during IME (Input Method Editor) composition, such as when typing CJK characters. Checking `!e.nativeEvent.isComposing` prevents this.

**Action:**
1. Always wrap disabled MUI buttons inside a `<span>` if they have an associated `Tooltip` explaining their disabled state or their action.
2. In React chat inputs or 'Enter-to-submit' text areas, always include `!e.nativeEvent.isComposing` in the condition along with `e.key === 'Enter'` to support global users seamlessly.
