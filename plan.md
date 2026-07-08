# VMTest6 Implementation Plan

## Summary

Create a single file `input.html` at the repository root containing a minimal, valid HTML5 page with one text input and nothing else. The repo currently has no HTML files, no build tooling, and no constraints that conflict with this task. The implementation is a single file-write operation.

## File to create

**Path:** `/var/lib/sally/sessions/d812ebd8-9eed-4fef-b533-e100baf04e81/repo/input.html`

**Exact contents:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Input</title>
</head>
<body>
<input type="text">
</body>
</html>
```

This is 9 lines, UTF-8 encoded, no BOM. The file contains no CSS, no JavaScript, no external references, and no visible elements beyond the single text input.

## Validation criteria

Since no automated tests are required, correctness is confirmed by checking these properties:

1. **File exists** at repo root as `input.html`.
2. **Encoding** is UTF-8 with no BOM (verify with `file input.html` or `xxd input.html | head`).
3. **DOCTYPE** is present on line 1 as `<!DOCTYPE html>`.
4. **html element** has `lang="en"` attribute.
5. **head** contains exactly `<meta charset="UTF-8">` and `<title>Input</title>`.
6. **body** contains exactly one `<input type="text">` element and nothing else.
7. **No CSS** -- no `<style>` tags, no `style` attributes, no `<link>` to stylesheets.
8. **No JavaScript** -- no `<script>` tags, no event-handler attributes.
9. **No extra visible elements** -- no labels, buttons, forms, headings, paragraphs, or text nodes with content.
10. **Input has no extra attributes** -- only `type="text"` is present.

Optional: open in a browser and visually confirm only a bare text input appears.

## Risks and mitigations

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| File accidentally includes a BOM | Very low | Write with a tool that defaults to UTF-8 without BOM; verify with `file` command |
| Trailing whitespace or extra newlines fail strict comparison | Low | Keep the file minimal; trim if needed |
| File placed in wrong directory | Very low | Use absolute path when writing |
| Conflict with existing files | None | No `input.html` exists in the repo |

## Implementation sequence

1. **Write the file.** Create `input.html` at the repo root with the exact contents shown above.
2. **Verify encoding.** Run `file input.html` to confirm UTF-8 and no BOM.
3. **Verify structure.** Run `cat -A input.html` to inspect for unexpected characters.
4. **Commit.** Stage and commit with an appropriate message on the `vmtest6` branch.
