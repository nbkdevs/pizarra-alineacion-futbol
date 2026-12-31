#!/usr/bin/env node
"use strict";
const { analizarAlineacion, dibujarCampo, listarSistemas } = require("./index");
const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) {
  console.log("Uso: pizarra-alineacion --sistema <4-3-3|4-4-2|3-5-2|4-2-3-1|5-3-2|3-4-3> [--edades 28,25,...]");
  process.exit(0);
}
let sistema = "4-3-3";
let edades = [];
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--sistema" && args[i + 1]) sistema = args[++i];
  else if (args[i] === "--edades" && args[i + 1]) edades = args[++i].split(",").map((s) => Number(s.trim()));
}
try {
  const res = analizarAlineacion(sistema, edades);
  console.log(dibujarCampo(sistema));
  console.log(JSON.stringify(res, null, 2));
} catch (err) {
  console.error("Error:", err.message);
  console.error("Sistemas disponibles:", listarSistemas().join(", "));
  process.exit(1);
}
