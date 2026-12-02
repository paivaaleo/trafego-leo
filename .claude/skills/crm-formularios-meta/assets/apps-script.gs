/**
 * CRM Match — ponte entre a planilha e o app (lê + grava status)
 *
 * Cole isto em Extensões → Apps Script da planilha de leads do cliente.
 * Deploy: Implantar → Nova implantação → App da Web →
 *         Executar como: Eu · Quem pode acessar: Qualquer pessoa
 * Copie a URL /exec e coloque em APPS_SCRIPT_URL no app HTML.
 *
 * Grava o status do kanban numa aba separada CRM_STATUS (criada sozinha).
 * Nunca toca nas abas dos empreendimentos — quem escreve nelas é o Meta.
 */

var ABA_STATUS = "CRM_STATUS";

function doGet(e) {
  var planilha = SpreadsheetApp.getActiveSpreadsheet();
  var pedidas = e.parameter.abas
    ? e.parameter.abas.split(",").map(function (s) { return s.trim(); })
    : planilha.getSheets().map(function (s) { return s.getName(); });

  var abas = {};
  pedidas.forEach(function (nome) {
    var aba = planilha.getSheetByName(nome);
    abas[nome] = aba ? lerAba(aba) : null;
  });

  return json({ abas: abas, status: lerStatus() });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var corpo = JSON.parse(e.postData.contents);
    if (corpo.acao === "salvarEtapa") {
      salvarEtapa(corpo.id, corpo.etapa, corpo.quem);
      return json({ ok: true });
    }
    return json({ ok: false, erro: "acao desconhecida" });
  } catch (err) {
    return json({ ok: false, erro: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function abaStatus() {
  var planilha = SpreadsheetApp.getActiveSpreadsheet();
  var aba = planilha.getSheetByName(ABA_STATUS);
  if (!aba) {
    aba = planilha.insertSheet(ABA_STATUS);
    aba.appendRow(["lead_id", "etapa", "atualizado_em", "por"]);
    aba.setFrozenRows(1);
  }
  return aba;
}

function lerStatus() {
  var aba = abaStatus();
  var valores = aba.getDataRange().getValues();
  var mapa = {};
  for (var i = 1; i < valores.length; i++) {
    var id = String(valores[i][0] || "").trim();
    if (!id) continue;
    mapa[id] = {
      etapa: String(valores[i][1] || "novo"),
      quando: valores[i][2] ? String(valores[i][2]) : "",
      quem: String(valores[i][3] || "")
    };
  }
  return mapa;
}

function salvarEtapa(id, etapa, quem) {
  var aba = abaStatus();
  var ids = aba.getRange(1, 1, Math.max(aba.getLastRow(), 1), 1).getValues();
  var quando = Utilities.formatDate(new Date(), "GMT-3", "yyyy-MM-dd'T'HH:mm:ssXXX");
  for (var i = 1; i < ids.length; i++) {
    if (String(ids[i][0]).trim() === String(id).trim()) {
      aba.getRange(i + 1, 2, 1, 3).setValues([[etapa, quando, quem]]);
      return;
    }
  }
  aba.appendRow([id, etapa, quando, quem]);
}

function lerAba(aba) {
  var valores = aba.getDataRange().getValues();
  if (valores.length < 2) return [];
  var cabecalho = valores[0];
  var linhas = [];
  for (var i = 1; i < valores.length; i++) {
    var vazia = valores[i].every(function (v) { return v === ""; });
    if (vazia) continue;
    var obj = {};
    for (var j = 0; j < cabecalho.length; j++) {
      var chave = String(cabecalho[j]).trim();
      if (!chave) continue;
      var valor = valores[i][j];
      if (Object.prototype.toString.call(valor) === "[object Date]") {
        valor = Utilities.formatDate(valor, "GMT-3", "yyyy-MM-dd'T'HH:mm:ssXXX");
      } else if (valor !== "" && valor !== null) {
        valor = String(valor);
      }
      obj[chave] = valor;
    }
    linhas.push(obj);
  }
  return linhas;
}

function json(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
