import { admite, normalizar, rechazado } from "../dominio/descarga.ts";
import { registrar } from "../infraestructura/planes.ts";

function preparar(carpeta: string) {
  return registrar({ familia: "archivo", opcion: carpeta });
}

export function previsualizar(entrada: string) {
  const carpeta = normalizar(entrada);
  if (!admite(carpeta)) return rechazado();
  return preparar(carpeta);
}

export function confirmar(entrada: string) {
  const carpeta = normalizar(entrada);
  if (!admite(carpeta)) return rechazado();
  return preparar(carpeta);
}
