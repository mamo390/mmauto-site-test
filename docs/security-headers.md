# Security headers (CSP) for mmautocenter.ca

The pages no longer contain inline JavaScript: the chat code is in `/app.js`, the root
redirect is in `/go.js`, and page settings sit in a `<script type="application/json" id="mmcfg">`
data block (not executed). The hero video is served from `/img/`, not from cdn.jsdelivr.net.

The CSP header is set on the hosting server (not in this repository). Test first in
report-only mode, then switch the same line to `Content-Security-Policy`:

```
Header always set Content-Security-Policy-Report-Only "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'self' https://wzfdeihefnobnnoafajd.supabase.co https://vpic.nhtsa.dot.gov https://n8n-xj7o.srv1444576.hstgr.cloud; frame-ancestors 'self'; base-uri 'self'; form-action 'self'; object-src 'none'"
```

`style-src` keeps `'unsafe-inline'` because the page CSS is inlined; that is lower risk than inline scripts.
