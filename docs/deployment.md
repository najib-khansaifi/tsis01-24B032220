# Deployment on InfinityFree (Task 8) — step by step

1. Create a free account at infinityfree.com (use your own email; **never share the password** in any submitted file).
2. In the client area choose **Create Account** (hosting) and then a **free subdomain** (for example `24b032220.freedev.app`). Note: this puts the student ID in the public URL; choose a different name (for example `najibullah-portfolio`) if you prefer not to show it.
3. Wait until the account is *Active* (a few minutes), then open **Control Panel → Online File Manager** (or use FTP with FileZilla).
4. Open the `htdocs` folder. Delete the default `index2.html` if present.
5. On your computer run `python3 build.py`, then upload **the contents** of `dist/` (not the folder itself): `index.html`, `404.html`, `.htaccess`, `robots.txt`, `favicon.svg`, and the folders `en`, `kk`, `ru`, `ps`, `css`, `js`, `assets`. Show hidden files so `.htaccess` is included.
6. Free SSL: in the client area open **Free SSL Certificates**, request a certificate for the subdomain (InfinityFree subdomains usually already have HTTPS; open `https://your-subdomain/` to check).
7. Test both `http://` and `https://` addresses immediately. If the browser says **"too many redirects"**, delete the redirect block (the 4 lines starting with `RewriteEngine On`) from `.htaccess` on the server and re-upload; HTTPS will still work if you open the https:// address.
8. Check every language, every page, the mobile layout, the contact form and the 404 page (open `https://your-subdomain/nothing`) on the live site. Check that Kazakh and Russian letters and Pashto right-to-left text display correctly.
9. Record the public URL, final commit id (`git rev-parse --short HEAD`), date and screenshots in `04_Demo.txt` and the report.

Known limits of the free plan: a free-hosting banner or ads may be injected by the provider on some pages; no server-side security headers beyond `.htaccess`; no guaranteed uptime. The `.htaccess` behaviour on the real host was not testable from the development environment.
