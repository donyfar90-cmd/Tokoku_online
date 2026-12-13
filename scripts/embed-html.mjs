// Tanam web pelanggan + admin + ikon ke worker.js (Node, dipakai oleh `npm run build`).
import { readFileSync, writeFileSync } from 'node:fs';
const cust = readFileSync('www_customer/index.html', 'utf8');
const admin = readFileSync('www_owner/index.html', 'utf8');
const icon = readFileSync('www_customer/icon-192.png').toString('base64');
const js = s => JSON.stringify(s).replace(/<\//g, '<\\/').replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029');
const block = '// <<EMBED_START>>\n' +
  `const INDEX_HTML = ${js(cust)};\n` +
  `const ADMIN_HTML = ${js(admin)};\n` +
  `const ICON_B64 = ${JSON.stringify(icon)};\n` +
  '// <<EMBED_END>>';
const src = readFileSync('worker.js', 'utf8');
const out = src.replace(/\/\/ <<EMBED_START>>[\s\S]*?\/\/ <<EMBED_END>>/, () => block);
writeFileSync('worker.js', out);
console.log('embedded: customer', cust.length, 'admin', admin.length);
