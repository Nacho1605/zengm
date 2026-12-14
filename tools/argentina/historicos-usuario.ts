// Temporadas y ajustes de los históricos que pidió el usuario (desde la v3.5.18:
// data/argentina/historicos/temporadas-usuario.json, por el nombre del anuario
// y el nacimiento de la tanda). Lo usan historicos.ts (al armar) y las páginas
// (retirados-web.ts y escalera-web.ts, para los partidos y goles de la
// carrera).
import { readFileSync } from "node:fs";

export type TemporadaUsuario = { temporada: number; club: string; pj: number; titular: number; goles: number; ovr?: number; pos?: string; nota?: string };
export type Usuario = {
	nombre: string;
	retiro?: number;
	notaRetiro?: string;
	temporadas?: TemporadaUsuario[];
	ovr?: Record<string, { ovr?: number; suma?: number; nota?: string }>;
	asistencias?: { referencia?: number; lider?: boolean; nota?: string };
	// El OVR más alto que puede tener en cualquier temporada, después de los
	// premios y la jerarquía (desde el 10/12/2026; Vidallé 71, el usuario:
	// "me gustaría mantener a Vidallé en 71 OVR", con el Guante 1985 que lo
	// empujaba a 74)
	tope?: { ovr: number; nota?: string };
};

export const USUARIO: Record<string, Usuario> = JSON.parse(
	readFileSync(new URL("../../data/argentina/historicos/temporadas-usuario.json", import.meta.url), "utf8"),
).jugadores;

export const claveUsuario = (e: { anuario: string; nacimiento: number }) => `${e.anuario}|${e.nacimiento}`;
export const usuarioDe = (e: { anuario: string; nacimiento: number }): Usuario | undefined => USUARIO[claveUsuario(e)];

// Las filas de carrera de la tanda más las del usuario (en el formato de la
// tanda), por temporada
export const filasUsuario = (e: any) =>
	(usuarioDe(e)?.temporadas ?? []).map((t) => ({
		temporada: t.temporada,
		club: t.club,
		clubAnuario: null,
		pj: t.pj,
		titular: t.titular,
		entro: t.pj - t.titular,
		goles: t.goles,
		usuario: true,
	}));
export const carreraConUsuario = (e: any) => [...e.carrera, ...filasUsuario(e)].sort((a, b) => a.temporada - b.temporada);

// La clave de un histórico en historicos/desde-juego.json y
// historicos/rasgos.json (desde la v3.5.18): su nombre; si en las tandas hay
// otro con el mismo nombre ("homonimo": Bernabé Ferreyra de 1912 y de 1958,
// Antonio Sastre de 1912 y de 1945), el nombre y el nacimiento de la tanda
export const nombreTanda = (e: any) => [e.nombre, e.apellido].filter(Boolean).join(" ");
// Desde el 14/12/2026, también "mismoNombre" (historicos-tanda.py): dos sin
// "homonimo" que quedaron con el mismo nombre después de que el usuario
// corrigió uno (Alfredo Pérez de 1929 y de 1951; Carlos Alberto Vidal de 1947
// y de 1963): lo anotado para uno se les aplicaba a los dos
export const claveHistorico = (e: any) => (e.homonimo || e.mismoNombre ? `${nombreTanda(e)} (${e.nacimiento})` : nombreTanda(e));
