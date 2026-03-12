
## 2024-05-15 - Input Handling and Tooltips on Disabled Elements in React/MUI
**Learning:** When users use IME (Input Method Editors) or non-Latin keyboards, `Enter` keydown events are fired while composing, which can trigger premature submissions. Additionally, Tooltips won't trigger on disabled MUI elements because disabled elements don't fire pointer events.
**Action:** Always check `!e.nativeEvent.isComposing` and `!e.shiftKey` before sending on Enter in chat inputs. Always wrap disabled icon buttons inside a `<span>` element if you want the tooltip to remain accessible.
