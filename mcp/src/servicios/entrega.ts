import { admite, normalizar, rechazado } from "../dominio/entrega.ts";
import { registrar } from "../infraestructura/planes.ts";

function preparar(campo: string) {
  return registrar({ familia: "proyeccion", opcion: campo });
}

export function previsualizar(entrada: string) {
  const campo = normalizar(entrada);
  return preparar(campo);
}

export function confirmar(entrada: string) {
  const campo = normalizar(entrada);
  if (!admite(campo)) return rechazado();
  return preparar(campo);
}
