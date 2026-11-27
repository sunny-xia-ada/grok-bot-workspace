# webpush-draft (NOT committed anywhere)
Files to copy into the repo root: sw.js, push.js, manifest.json (replace), index.html (1-line diff: `<script src="push.js" defer></script>` before </body>),
.github/workflows/push.yml, scripts/send-push.mjs, scripts/package.json.  `base/` = copy of origin/main index.html used for local tests only (do not copy).
Placeholders: push.js VAPID_PUBLIC_KEY.
