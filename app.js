"use strict";
const get = id => document.getElementById(id);

function add(parent, tag, text) {
  const element = document.createElement(tag);
  element.textContent = text;
  parent.append(element);
  return element;
}

function download(name, text) {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([text], {type:"application/json"}));
  link.download = name;
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

let report;
async function request(payload) {
  get("status").textContent = "Calculating…";
  const response = await fetch("/report", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)});
  const result = await response.json();
  if (!response.ok) throw Error(result.error);
  return result;
}

function renderCards(entries) {
  get("metrics").replaceChildren();
  for (const [label,value] of Object.entries(entries)) {
    add(add(get("metrics"), "article", label), "strong", value);
  }
}

get("export").onclick = () => {
  if (report) download("report.json", JSON.stringify(report,null,2));
};

let csv;
let selected = "";
async function refresh(file) {
  // Only one request may change the displayed report at a time.
  const controls = [get("category"), get("file"), get("export")];
  for (const control of controls) control.disabled = true;
  const category = file ? "" : get("category").value;
  try {
    if (file && file.size > 950000) throw Error("Choose a CSV under 950 KB.");
    let source = csv;
    if (file) {
      const bytes = await file.arrayBuffer();
      try {
        source = new TextDecoder("utf-8", {fatal: true}).decode(bytes);
      } catch {
        throw Error("Choose a UTF-8 CSV.");
      }
    }
    const next = await request({csv:source, category});
    csv = source;
    selected = category;
    report = next;
    get("category").replaceChildren();
    add(get("category"),"option","All categories").value = "";
    for (const name of report.categories) add(get("category"),"option",name).value = name;
    get("category").value = category;
    renderCards({Revenue:report.revenue,Cost:report.cost,Profit:report.gross_profit,
      Margin:report.margin_percent === null ? "—" : report.margin_percent+"%"});
    get("panels").replaceChildren();
    for (const [name,rows] of Object.entries({Products:report.product_sales, Categories:report.category_sales, Months:report.monthly_sales})) {
      const card = add(get("panels"),"article","");
      add(card,"h2",name);
      const max = Math.max(1,...Object.values(rows).map(Number));
      if (!Object.keys(rows).length) add(card,"p","No data for this breakdown.");
      for (const [label,value] of Object.entries(rows)) {
        const bar = add(add(card,"label",label+" · $"+value),"progress","");
        bar.max = max;
        bar.value = Number(value);
      }
    }
    get("status").textContent = report.units+" units · revenue by group";
  } catch (error) {
    get("category").value = selected;
    get("status").textContent = error.message + (report ? " Previous results retained." : "");
  } finally {
    for (const control of controls) control.disabled = false;
    if (file) get("file").value = "";
  }
}
get("category").onchange = () => refresh();
get("file").onchange = event => refresh(event.target.files[0]);
refresh();
