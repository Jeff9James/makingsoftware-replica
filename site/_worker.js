// Cloudflare Pages advanced-mode worker for the makingsoftware.com replica.
//
// Two things the plain static hosting bundle needs that a bare static host
// does not do on its own:
//
// 1. /_next/image?url=...&w=...&q=...
//    The site's own JavaScript requests every illustration through Next's
//    image proxy at runtime. serve.py emulates that locally. Here the request
//    is mapped through site/_data/media_map.json to the captured file under
//    /media/ and served from the static assets.
//
// 2. Literal percent-encoded chunk directory
//    Next's app-router chunks live under
//    _next/static/chunks/app/chapters/%5B...slug%5D/. The edge decodes the
//    path before asset lookup, so the literal name is retried re-encoded.
//
// Everything else falls straight through to the static assets.

import MEDIA_MAP from './_data/media_map.json';

const reencode = (p) => p.replace(/\[/g, '%5B').replace(/\]/g, '%5D');
const decode = (p) => {
  try {
    return decodeURIComponent(p);
  } catch {
    return p;
  }
};

function proxyTarget(original) {
  if (!original) return null;
  let path = original;
  if (/^https?:\/\//i.test(original)) {
    try {
      path = new URL(original).pathname;
    } catch {
      return null;
    }
  }
  path = decode(path.split('?')[0]);
  const hit = MEDIA_MAP[path];
  if (hit) return hit;
  // tolerate a trailing slash or a relative prefix
  const trimmed = path.replace(/\/+$/, '');
  return MEDIA_MAP[trimmed] || null;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === '/_next/image') {
      const local = proxyTarget(url.searchParams.get('url'));
      if (local) {
        const assetUrl = new URL(local, url.origin);
        const res = await env.ASSETS.fetch(new Request(assetUrl.toString(), request));
        if (res.status !== 404) return res;
      }
      return new Response('image not mirrored', { status: 404 });
    }

    // Chunk dir '[...slug]' is stored as '_slug_' (brackets are not reliably
    // served by Pages: the lookup falls through to an HTML page, which the
    // browser refuses as a script and the chapter page crashes).
    if (url.pathname === '/_vercel/insights/script.js') {
      return new Response('', { headers: { 'content-type': 'application/javascript' } });
    }
    const dp = decode(url.pathname);
    if (dp.includes('/chunks/app/chapters/[...slug]/')) {
      const alt = new URL(url.toString());
      alt.pathname = dp.replace('/chapters/[...slug]/', '/chapters/_slug_/');
      return env.ASSETS.fetch(new Request(alt.toString(), request));
    }

    const res = await env.ASSETS.fetch(request);
    if (res.status !== 404) return res;

    const attempts = [reencode(url.pathname), decode(url.pathname)];
    for (const candidate of attempts) {
      if (candidate === url.pathname) continue;
      const alt = new URL(url.toString());
      alt.pathname = candidate;
      const retry = await env.ASSETS.fetch(new Request(alt.toString(), request));
      if (retry.status !== 404) return retry;
    }
    return res;
  },
};
