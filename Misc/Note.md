1. from RCE to php-reverse-shell (upload function).
2. react2shell (CVE-2025-55182)
3. php2shell (CVE-2026-109618, CVE-2026-109619)
4. MariaDB default user: root.
5. check /.git; /robots.txt; /sitemap.xml.
6. HTTP1.1 -> check HTTP Request Smuggling.
7. Breaking Unauthorized by 'Change Request Method' in burp (check by changing HTTP method request. e.g.: POST-> POSTX, TRACE, ...).
8. Bypass two-factor authentication (2FA) by dropping the 2FA check request in Burp Intercept.
9. backlash (\\) in JavaScript can escape single or double quote (', ") when testing for XSS bypass.
10. Use hyphens (-) as arithmetic operators to chain payloads and break out of JavaScript string contexts without triggering syntax errors.
* ex: For 9. and 10. : var searchTerms = '\\\\' - alert()//'
* \&apos; ->   ' 
* \&quot; ->   "
* \&lt;   ->   <input
* \&gt;   ->   >

11. Template literal (Sign: `... 'backtick' ...`): You can perform calculations or call functions directly inside the ${...} syntax. 
12. An input accepts JSON; try testing it with XML.
13. Appending a tilde ~ at the end of a PHP file name is a common technique attackers use to try to access backup or temporary files created by text editors or version control systems
14. Try changing http request to bypass csrf token validation.
15. HTTP Header Injection (search term: /?search=) !??!?
16. Giá trị định danh có thể được truyền trực tiếp nhờ vào query url. VD: https://example.com/feedback?name=test truyền vào <input name="name">
17. Use stored-xss to steal CSRF token
18. Try Double Encoding (Mã hóa kép) hoặc Double-URL Encoding (Mã hóa URL hai lần) -> WAF Bypass (Vượt tường lửa ứng dụng web) hoặc Payload Obfuscation (Làm rối mã độc): Encode characters twice (a → %61 → %2561). (use Hackvertor Extension in Burp Suite)
19. IP Address Obfuscation: Rewrite an IP address in alternative number bases (127.0.0.1 → 2130706433 or 127.1) to bypass string-based blacklists in SSRF exploitation.
20. Các dịch vụ exposed ra internet được quét bởi nmap có thể được kết nối thông qua netcat và telnet qua địa chỉ ip và port (check nhanh bằng: telnet <ip_hoặc_domain> <port> để xem port có đang mở hay bị tường lửa chặn không).