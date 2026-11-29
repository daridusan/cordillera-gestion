import { admite, normalizar, rechazado } from "../dominio/empaquetado.ts";
import { registrar } from "../infraestructura/planes.ts";

function preparar(modo: string) {
  return registrar({ familia: "empaquetado", opcion: modo });
}

export function previsualizar(entrada: string) {
  const modo = normalizar(entrada);
  return preparar(modo);
}

export function confirmar(entrada: string) {
  const modo = normalizar(entrada);
  if (!admite(modo)) return rechazado();
  return preparar(modo);
}
