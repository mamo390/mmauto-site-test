# Security headers (CSP) for mmautocenter.ca

The pages no longer contain inline JavaScript: the chat code is in `/app.js`, the root
redirect is in `/go.js`, and page settings sit in a `<script type="application/json" id="mmcfg">`
data block (not executed). The hero video is served from `/img/`, not from cdn.jsdelivr.net.

The CSP header lives in `.htaccess` (PR #7, same as the file already on the cPanel host).
Once this change and #7 are live, change that file in two steps:

1. Test without blocking anything: add a second line next to the current header

```
Header always set Content-Security-Policy-Report-Only "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; media-src 'self'; font-src 'self' data:; connect-src 'self' https://wzfdeihefnobnnoafajd.supabase.co wss://wzfdeihefnobnnoafajd.supabase.co https://vpic.nhtsa.dot.gov; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'"
```

   and open /en/ and /ar/ with the browser console open: no "Content Security Policy" warnings means it is safe.

2. Replace the enforcing `Content-Security-Policy` line with the same value and remove the report-only line.

If the guarded chat AI (n8n) is switched on, add `https://n8n-xj7o.srv1444576.hstgr.cloud` to `connect-src`,
otherwise the browser blocks that call.

`style-src` keeps `'unsafe-inline'` because the page CSS is inlined; that is lower risk than inline scripts.
