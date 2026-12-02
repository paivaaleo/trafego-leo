#!/usr/bin/env node
// Ajudante da skill subindo-campanha-meta-app: fala com a API de Marketing da Meta usando o token do
// app HUB MATCH PERFORMANCE (usuário do sistema "Match Hub Sync"). O token vem do Secret Manager e
// nunca é impresso.
//
//   node meta.js whoami                       permissões do token e ativos atribuídos (contas, páginas)
//   node meta.js check act_<ID> [<PAGE_ID>]   pré-checagem: imprime OK ou FALTA para cada pré-requisito
//   node meta.js get "<caminho>" [--all]      leitura. Ex.: get "act_123/campaigns?fields=name,status"
//   node meta.js post "<caminho>" '<json>'    SIMULA (validate_only) campanha, conjunto, anúncio e criativo
//   node meta.js post "<caminho>" '<json>' --apply    GRAVA de verdade (só com ordem do Arthur)
//
// O JSON pode vir de arquivo: post "<caminho>" @corpo.json
const { execFileSync } = require('child_process');
const fs = require('fs');

const VERSION = process.env.META_GRAPH_VERSION || 'v21.0';
const G = `https://graph.facebook.com/${VERSION}`;
const VALIDATABLE = /\/(campaigns|adsets|ads|adcreatives)$/;

function readToken() {
  if (process.env.META_ACCESS_TOKEN) return process.env.META_ACCESS_TOKEN.trim();
  return execFileSync('gcloud', ['secrets', 'versions', 'access', 'latest', '--secret=META_ACCESS_TOKEN', '--project=SEU-PROJETO-GCP'],
    { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
}
const TOKEN = readToken();
if (!TOKEN) { console.error('Sem token: rode "gcloud auth login" e tente de novo.'); process.exit(1); }

const mask = (s) => String(s).split(TOKEN).join('***');
const out = (v) => console.log(mask(typeof v === 'string' ? v : JSON.stringify(v, null, 2)));
const withToken = (path) => `${G}/${path.replace(/^\//, '')}${path.includes('?') ? '&' : '?'}access_token=${encodeURIComponent(TOKEN)}`;

async function get(path) { return (await fetch(withToken(path))).json(); }
async function getAll(path) {
  let url = path, data = [];
  while (url) {
    const r = await get(url);
    if (r.error) return r;
    data = data.concat(r.data || []);
    url = r.paging && r.paging.next ? r.paging.next.replace(G + '/', '').replace(/[&?]access_token=[^&]+/, '') : null;
  }
  return { data };
}

function formBody(obj) {
  const body = new URLSearchParams();
  for (const [k, v] of Object.entries(obj)) body.set(k, typeof v === 'string' ? v : JSON.stringify(v));
  body.set('access_token', TOKEN);
  return body;
}

function describeError(e) {
  return { erro: e.message, titulo: e.error_user_title, detalhe: e.error_user_msg, codigo: e.code, subcodigo: e.error_subcode, fbtrace_id: e.fbtrace_id };
}

async function whoami() {
  const dbg = (await get(`debug_token?input_token=${encodeURIComponent(TOKEN)}`)).data || {};
  const me = await get('me?fields=id,name');
  out({ app: dbg.application, tipo: dbg.type, valido: dbg.is_valid, expira: dbg.expires_at ? new Date(dbg.expires_at * 1000).toISOString() : 'nunca', usuario: me.name, permissoes: dbg.scopes });
  const accounts = await getAll(`${me.id}/assigned_ad_accounts?fields=name,account_id,account_status&limit=100`);
  out({ contas_atribuidas: (accounts.data || []).map((a) => ({ nome: a.name, id: `act_${a.account_id}`, status: a.account_status })), erro: accounts.error && describeError(accounts.error) });
  const pages = await getAll(`${me.id}/assigned_pages?fields=name,tasks&limit=100`);
  out({ paginas_atribuidas: (pages.data || []).map((p) => ({ nome: p.name, id: p.id, tarefas: p.tasks })), erro: pages.error && describeError(pages.error) });
}


const REQUIRED_SCOPES = ['ads_management', 'ads_read', 'business_management', 'pages_manage_ads', 'pages_read_engagement', 'pages_show_list'];

async function check(actArg, pageArg) {
  const act = actArg.startsWith('act_') ? actArg : `act_${actArg}`;
  const lines = [];
  const mark = (ok, text) => { lines.push(`${ok ? 'OK   ' : 'FALTA'} ${text}`); return ok; };
  const dbg = (await get(`debug_token?input_token=${encodeURIComponent(TOKEN)}`)).data || {};
  mark(dbg.is_valid === true, `token válido (${dbg.application || 'app desconhecido'})`);
  const missing = REQUIRED_SCOPES.filter((x) => !(dbg.scopes || []).includes(x));
  mark(!missing.length, missing.length ? `permissões do token ausentes: ${missing.join(', ')}` : `permissões do token: ${REQUIRED_SCOPES.join(', ')}`);
  const me = await get('me?fields=id');
  const accounts = await getAll(`${me.id}/assigned_ad_accounts?fields=account_id&limit=100`);
  mark((accounts.data || []).some((a) => `act_${a.account_id}` === act), `conta ${act} atribuída ao Match Hub Sync`);
  const acc = await get(`${act}?fields=name,account_status,disable_reason,currency,funding_source_details{display_string,type}`);
  if (acc.error) mark(false, `ler a conta: ${acc.error.message}`);
  else {
    mark(acc.account_status === 1, `conta "${acc.name}" ativa (account_status ${acc.account_status}, motivo ${acc.disable_reason})`);
    const f = acc.funding_source_details;
    mark(Boolean(f), f ? `pagamento: ${f.display_string}` : 'sem forma de pagamento: cria, mas não roda');
    if (f && /R\$\s?0,00/.test(f.display_string)) mark(false, 'saldo zerado na conta pré-paga: cria, mas não roda até recarregar');
  }
  if (pageArg) {
    const pages = await getAll(`${me.id}/assigned_pages?fields=name,tasks&limit=100`);
    const page = (pages.data || []).find((p) => p.id === pageArg);
    mark(Boolean(page), page ? `página "${page.name}" atribuída` : `página ${pageArg} NÃO atribuída ao Match Hub Sync (a leitura da página dá erro #10 por isso)`);
    if (page) {
      mark((page.tasks || []).includes('ADVERTISE'), `tarefa ADVERTISE na página (${(page.tasks || []).join(', ')})`);
      const pd = await get(`${pageArg}?fields=instagram_business_account,leadgen_tos_accepted`);
      mark(Boolean(pd.instagram_business_account), pd.instagram_business_account ? `Instagram ligado à página (id ${pd.instagram_business_account.id})` : 'sem Instagram ligado à página');
      lines.push(`INFO  termos de formulário de lead aceitos: ${pd.leadgen_tos_accepted === true ? 'sim' : 'não'}`);
    }
  } else lines.push('INFO  página não informada: rode "check act_<ID> <PAGE_ID>" para conferir a página');
  console.log(mask(lines.join('\n')));
  process.exit(lines.some((l) => l.startsWith('FALTA')) ? 1 : 0);
}

async function post(path, raw, apply) {
  const clean = path.replace(/^\//, '');
  const json = raw.startsWith('@') ? fs.readFileSync(raw.slice(1), 'utf8') : raw;
  const payload = JSON.parse(json);
  if (!apply && !VALIDATABLE.test(clean.split('?')[0])) {
    console.error(`"${clean}" não tem simulação. Só rode com --apply e com ordem do Arthur.`);
    process.exit(2);
  }
  if (!apply) payload.execution_options = ['validate_only'];
  const r = await (await fetch(`${G}/${clean}`, { method: 'POST', body: formBody(payload) })).json();
  if (r.error) { out({ ok: false, ...describeError(r.error) }); process.exit(1); }
  out({ ok: true, modo: apply ? 'GRAVADO' : 'simulação (nada foi criado)', resposta: r });
}

(async () => {
  const [cmd, a, b] = process.argv.slice(2).filter((x) => x !== '--apply' && x !== '--all');
  const apply = process.argv.includes('--apply');
  if (cmd === 'whoami') return whoami();
  if (cmd === 'check' && a) return check(a, b);
  if (cmd === 'get' && a) { const r = process.argv.includes('--all') ? await getAll(a) : await get(a); return out(r); }
  if (cmd === 'post' && a && b) return post(a, b, apply);
  console.error('Uso: whoami | check act_<ID> [<PAGE_ID>] | get "<caminho>" [--all] | post "<caminho>" \'<json>\' [--apply]');
  process.exit(1);
})().catch((e) => { console.error(mask(e.message)); process.exit(1); });
