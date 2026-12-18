const enc = new TextEncoder();
async function validSig(raw, header, secret) {
  if (!secret) return true;
  if (!header || !header.startsWith('sha256=')) return false;
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, enc.encode(raw));
  const hex = [...new Uint8Array(sig)].map(b => b.toString(16).padStart(2, '0')).join('');
  return hex === header.slice(7);
}
function att(m) { const a = (m.attachments || [])[0]; return a ? '[' + (a.type || 'ֆայլ') + '] ' + ((a.payload && a.payload.url) || '') : ''; }
function parse(b) {
  const out = [];
  const ch = b.object === 'instagram' ? 'Instagram' : b.object === 'page' ? 'Facebook' : null;
  for (const e of b.entry || []) {
    if (ch) {
      for (const m of e.messaging || []) {
        if (!m.message) continue;
        const echo = !!m.message.is_echo;
        out.push(echo ? { echo: true, to: m.recipient.id, mid: m.message.mid, ts: m.timestamp, channel: ch }
          : { channel: ch, type: 'Նամակ', from: m.sender.id, text: m.message.text || att(m.message), mid: m.message.mid, ts: m.timestamp });
      }
      for (const c of e.changes || []) {
        const v = c.value || {};
        if (c.field === 'comments' || c.field === 'feed' && v.item === 'comment' && v.verb === 'add') {
          out.push({ channel: ch, type: 'Մեկնաբանություն', from: (v.from && v.from.id) || '', name: (v.from && (v.from.username || v.from.name)) || '', text: v.text || v.message || '', mid: v.id || v.comment_id, ts: Date.now() });
        }
      }
    }
    if (b.object === 'whatsapp_business_account') {
      for (const c of e.changes || []) {
        const v = c.value || {};
        const names = {}; (v.contacts || []).forEach(x => names[x.wa_id] = x.profile && x.profile.name);
        for (const m of v.messages || []) {
          const t = m.text ? m.text.body : m.type === 'button' ? m.button.text : m.type === 'interactive' ? JSON.stringify(m.interactive) : '[' + m.type + ']' + (m[m.type] && m[m.type].caption ? ' ' + m[m.type].caption : '');
          out.push({ channel: 'WhatsApp', type: 'Նամակ', from: '+' + m.from, name: names[m.from] || '', text: t, mid: m.id, ts: Number(m.timestamp) * 1000 });
        }
        for (const m of v.message_echoes || []) out.push({ echo: true, to: '+' + m.to, mid: m.id, ts: Number(m.timestamp) * 1000, channel: 'WhatsApp' });
      }
    }
  }
  return out;
}
export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (req.method === 'GET') {
      if (url.searchParams.get('hub.mode') === 'subscribe') {
        return url.searchParams.get('hub.verify_token') === env.VERIFY_TOKEN ? new Response(url.searchParams.get('hub.challenge')) : new Response('forbidden', { status: 403 });
      }
      return new Response('Boba Shop inbox: ok');
    }
    if (req.method !== 'POST') return new Response('method', { status: 405 });
    const raw = await req.text();
    if (!(await validSig(raw, req.headers.get('x-hub-signature-256'), env.APP_SECRET))) return new Response('bad signature', { status: 401 });
    let b; try { b = JSON.parse(raw); } catch (e) { return new Response('bad json', { status: 400 }); }
    const items = parse(b);
    if (items.length) ctx.waitUntil(fetch(env.GAS_URL, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ key: env.GAS_KEY, items }), redirect: 'follow' }));
    return new Response('EVENT_RECEIVED');
  }
};
