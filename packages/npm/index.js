"use strict";

const SISTEMAS = {
  "4-3-3": { def: 4, med: 3, del: 3, perfil: "Ofensivo por bandas" },
  "4-4-2": { def: 4, med: 4, del: 2, perfil: "Equilibrado clásico" },
  "3-5-2": { def: 3, med: 5, del: 2, perfil: "Control del mediocampo" },
  "4-2-3-1": { def: 4, med: 5, del: 1, perfil: "Doble pivote y mediapunta" },
  "5-3-2": { def: 5, med: 3, del: 2, perfil: "Solidez defensiva y contragolpe" },
  "3-4-3": { def: 3, med: 4, del: 3, perfil: "Presión alta y amplitud" },
};

function listarSistemas() {
  return Object.keys(SISTEMAS);
}

function validarSistema(sistema) {
  const cfg = SISTEMAS[sistema];
  if (!cfg) {
    throw new Error(`Sistema no soportado: ${sistema}. Usa: ${listarSistemas().join(", ")}`);
  }
  return cfg;
}

function analizarAlineacion(sistema, edades = []) {
  const cfg = validarSistema(sistema);
  if (cfg.def + cfg.med + cfg.del !== 10) {
    throw new Error("El sistema táctico debe sumar 10 jugadores de campo.");
  }
  let edadMedia = null;
  let sub23 = 0;
  let veteranos = 0;
  if (Array.isArray(edades) && edades.length > 0) {
    if (edades.length !== 11) {
      throw new Error(`Se esperaban 11 edades (1 portero + 10 campo), recibidas: ${edades.length}`);
    }
    const nums = edades.map(Number);
    if (nums.some((n) => !Number.isFinite(n) || n < 15 || n > 48)) {
      throw new Error("Todas las edades deben estar entre 15 y 48 años.");
    }
    edadMedia = Number((nums.reduce((a, b) => a + b, 0) / 11).toFixed(2));
    sub23 = nums.filter((n) => n <= 23).length;
    veteranos = nums.filter((n) => n >= 30).length;
  }

  const desviacion = Math.abs(cfg.def - 4) * 7 + Math.abs(cfg.med - 4) * 5 + Math.abs(cfg.del - 2) * 6;
  let indiceEquilibrio = Math.max(40, Math.min(100, 96 - desviacion));
  if (edadMedia !== null) {
    indiceEquilibrio = Math.max(30, Math.min(100, Math.round(indiceEquilibrio - Math.abs(edadMedia - 26.5) * 2.2)));
  }

  return {
    sistema,
    porteros: 1,
    defensas: cfg.def,
    centrocampistas: cfg.med,
    delanteros: cfg.del,
    totalJugadores: 11,
    perfil: cfg.perfil,
    distribucionPct: {
      defensa: Number((cfg.def * 10).toFixed(1)),
      medio: Number((cfg.med * 10).toFixed(1)),
      ataque: Number((cfg.del * 10).toFixed(1)),
    },
    edadMedia,
    sub23,
    veteranos,
    indiceEquilibrio,
  };
}

function dibujarCampo(sistema) {
  const cfg = validarSistema(sistema);
  const linea = (etq, n) => {
    const tokens = Array.from({ length: n }, (_, i) => `[${etq}${i + 1}]`).join("  ");
    const pad = Math.max(0, Math.floor((38 - tokens.length) / 2));
    return "|" + " ".repeat(pad) + tokens + " ".repeat(Math.max(0, 38 - pad - tokens.length)) + "|";
  };
  return [
    "+--------------------------------------+",
    `|        PIZARRA FUTBOL 11 (${sistema.padEnd(7)})   |`,
    "+--------------------------------------+",
    linea("DEL", cfg.del),
    "|                                      |",
    linea("MED", cfg.med),
    "|             ----------               |",
    linea("DEF", cfg.def),
    "|                                      |",
    linea("POR", 1),
    "+--------------------------------------+",
  ].join("\n");
}

module.exports = { SISTEMAS, listarSistemas, validarSistema, analizarAlineacion, dibujarCampo };
